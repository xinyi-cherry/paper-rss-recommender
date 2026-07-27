#!/usr/bin/env python3
"""Collect paper RSS/Atom entries and optionally keyword-rank them."""

from __future__ import annotations

import argparse
import datetime as dt
import email.utils
import html
import json
import re
import sys
import textwrap
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


DEFAULT_SETTINGS = {
    "max_items_per_feed": 50,
    "max_recommendations": 25,
    "min_score": 1.0,
    "lookback_days": 14,
    "daily_lookback_days": 2,
    "daily_include_undated": False,
    "title_weight": 3.0,
    "summary_weight": 1.0,
    "category_weight": 1.5,
    "recent_bonus": 1.0,
    "exclude_penalty": 4.0,
    "include_below_threshold": False,
}


@dataclass
class Feed:
    url: str
    name: str = ""


@dataclass
class Direction:
    name: str
    keywords: list[str]
    required_keywords: list[str] = field(default_factory=list)
    exclude_keywords: list[str] = field(default_factory=list)
    weight: float = 1.0


@dataclass
class Paper:
    title: str
    link: str
    summary: str
    authors: list[str]
    categories: list[str]
    published: dt.datetime | None
    feed_name: str
    feed_url: str


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", required=True, help="YAML or JSON config path")
    parser.add_argument("--output", required=True, help="Markdown report path")
    parser.add_argument("--date", default=today_string(), help="Report date, default: today")
    parser.add_argument(
        "--mode",
        choices=("digest", "daily-digest", "keyword-rank"),
        default="digest",
        help="digest collects candidates for Codex analysis; daily-digest keeps today's/yesterday's research dynamics; keyword-rank uses deterministic keyword scoring.",
    )
    args = parser.parse_args()

    config = load_config(Path(args.config))
    feeds = parse_feeds(config.get("feeds", []))
    directions = parse_directions(config.get("research_directions", []))
    settings = {**DEFAULT_SETTINGS, **(config.get("settings") or {})}

    if not feeds:
        raise SystemExit("Config must include at least one feed.")
    if not directions:
        raise SystemExit("Config must include at least one research direction.")

    papers: list[Paper] = []
    errors: list[str] = []
    for feed in feeds:
        try:
            papers.extend(fetch_feed(feed, int(settings["max_items_per_feed"])))
        except Exception as exc:  # noqa: BLE001 - show all feed failures in report.
            errors.append(f"{feed.name or feed.url}: {exc}")

    papers = dedupe_papers(papers)
    if args.mode == "keyword-rank":
        ranked = rank_papers(papers, directions, settings)
        report = render_report(args.date, ranked, directions, settings, errors)
        count = len(ranked)
    elif args.mode == "daily-digest":
        daily_papers = filter_daily_papers(papers, args.date, settings)
        report = render_daily_digest(args.date, daily_papers, directions, settings, errors, len(papers))
        count = len(daily_papers)
    else:
        report = render_digest(args.date, papers, directions, settings, errors)
        count = len(papers)
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(report, encoding="utf-8")
    print(f"Wrote {output} with {count} candidate papers.")
    return 0


def today_string() -> str:
    return dt.datetime.now().date().isoformat()


def load_config(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    if path.suffix.lower() == ".json":
        return json.loads(text)
    try:
        import yaml  # type: ignore

        loaded = yaml.safe_load(text)
        return loaded or {}
    except ImportError:
        return parse_simple_yaml(text)


def parse_simple_yaml(text: str) -> dict[str, Any]:
    """Parse the simple list/dict/scalar YAML shape used by the example config."""
    result: dict[str, Any] = {}
    current_section: str | None = None
    current_item: dict[str, Any] | None = None
    current_list_key: str | None = None

    for raw_line in text.splitlines():
        if not raw_line.strip() or raw_line.lstrip().startswith("#"):
            continue
        indent = len(raw_line) - len(raw_line.lstrip(" "))
        line = raw_line.strip()

        if indent == 0 and line.endswith(":"):
            current_section = line[:-1]
            result[current_section] = [] if current_section in {"feeds", "research_directions"} else {}
            current_item = None
            current_list_key = None
            continue

        if current_section is None:
            continue

        section_value = result[current_section]
        if isinstance(section_value, list):
            if line.startswith("- "):
                remainder = line[2:]
                if ":" in remainder:
                    key, value = split_key_value(remainder)
                    current_item = {key: parse_scalar(value)}
                    section_value.append(current_item)
                    current_list_key = None
                elif current_list_key and current_item is not None:
                    current_item.setdefault(current_list_key, []).append(parse_scalar(remainder))
                continue
            if current_item is not None and ":" in line:
                key, value = split_key_value(line)
                if value == "":
                    current_item[key] = []
                    current_list_key = key
                else:
                    current_item[key] = parse_scalar(value)
                    current_list_key = None
            continue

        if isinstance(section_value, dict) and ":" in line:
            key, value = split_key_value(line)
            section_value[key] = parse_scalar(value)

    return result


def split_key_value(text: str) -> tuple[str, str]:
    key, value = text.split(":", 1)
    return key.strip(), value.strip()


def parse_scalar(value: str) -> Any:
    value = value.strip().strip('"').strip("'")
    if value.lower() in {"true", "false"}:
        return value.lower() == "true"
    try:
        if "." in value:
            return float(value)
        return int(value)
    except ValueError:
        return value


def parse_feeds(raw_feeds: list[dict[str, Any]]) -> list[Feed]:
    return [Feed(url=str(item["url"]), name=str(item.get("name", ""))) for item in raw_feeds if item.get("url")]


def parse_directions(raw_directions: list[dict[str, Any]]) -> list[Direction]:
    directions: list[Direction] = []
    for item in raw_directions:
        keywords = as_string_list(item.get("keywords", []))
        if not item.get("name") or not keywords:
            continue
        directions.append(
            Direction(
                name=str(item["name"]),
                keywords=keywords,
                required_keywords=as_string_list(item.get("required_keywords", [])),
                exclude_keywords=as_string_list(item.get("exclude_keywords", [])),
                weight=float(item.get("weight", 1.0)),
            )
        )
    return directions


def as_string_list(value: Any) -> list[str]:
    if value is None:
        return []
    if isinstance(value, str):
        return [value]
    return [str(item) for item in value]


def fetch_feed(feed: Feed, max_items: int) -> list[Paper]:
    request = urllib.request.Request(
        feed.url,
        headers={"User-Agent": "paper-rss-recommender/1.0"},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        data = response.read()
    root = ET.fromstring(data)
    if root.tag.endswith("feed"):
        papers = parse_atom(root, feed)
    else:
        papers = parse_rss(root, feed)
    return papers[:max_items]


def parse_rss(root: ET.Element, feed: Feed) -> list[Paper]:
    channel = root.find("channel")
    items = channel.findall("item") if channel is not None else root.findall(".//item")
    feed_title = text_of(channel, "title") if channel is not None else ""
    return [paper_from_rss_item(item, feed, feed_title) for item in items]


def paper_from_rss_item(item: ET.Element, feed: Feed, feed_title: str) -> Paper:
    categories = [clean_text(cat.text or "") for cat in item.findall("category")]
    authors = [clean_text(author.text or "") for author in item.findall("author")]
    creator = item.find("{http://purl.org/dc/elements/1.1/}creator")
    if creator is not None and creator.text:
        authors.append(clean_text(creator.text))
    return Paper(
        title=clean_text(text_of(item, "title")),
        link=text_of(item, "link"),
        summary=clean_text(text_of(item, "description")),
        authors=authors,
        categories=categories,
        published=parse_date(text_of(item, "pubDate") or text_of(item, "{http://purl.org/dc/elements/1.1/}date")),
        feed_name=feed.name or feed_title or feed.url,
        feed_url=feed.url,
    )


def parse_atom(root: ET.Element, feed: Feed) -> list[Paper]:
    ns = namespace(root.tag)
    entries = root.findall(f"{ns}entry")
    feed_title = text_of(root, f"{ns}title")
    return [paper_from_atom_entry(entry, feed, feed_title, ns) for entry in entries]


def paper_from_atom_entry(entry: ET.Element, feed: Feed, feed_title: str, ns: str) -> Paper:
    link = ""
    for link_el in entry.findall(f"{ns}link"):
        rel = link_el.attrib.get("rel", "alternate")
        if rel == "alternate" and link_el.attrib.get("href"):
            link = link_el.attrib["href"]
            break
    if not link:
        link = text_of(entry, f"{ns}id")
    authors = [clean_text(text_of(author, f"{ns}name")) for author in entry.findall(f"{ns}author")]
    categories = [cat.attrib.get("term", "") for cat in entry.findall(f"{ns}category")]
    summary = text_of(entry, f"{ns}summary") or text_of(entry, f"{ns}content")
    return Paper(
        title=clean_text(text_of(entry, f"{ns}title")),
        link=link,
        summary=clean_text(summary),
        authors=[author for author in authors if author],
        categories=[clean_text(cat) for cat in categories if cat],
        published=parse_date(text_of(entry, f"{ns}published") or text_of(entry, f"{ns}updated")),
        feed_name=feed.name or feed_title or feed.url,
        feed_url=feed.url,
    )


def namespace(tag: str) -> str:
    if tag.startswith("{"):
        return tag.split("}", 1)[0] + "}"
    return ""


def text_of(element: ET.Element | None, tag: str) -> str:
    if element is None:
        return ""
    found = element.find(tag)
    return found.text.strip() if found is not None and found.text else ""


def clean_text(value: str) -> str:
    value = html.unescape(value)
    value = re.sub(r"<[^>]+>", " ", value)
    value = re.sub(r"\s+", " ", value)
    return value.strip()


def parse_date(value: str) -> dt.datetime | None:
    if not value:
        return None
    try:
        parsed = email.utils.parsedate_to_datetime(value)
        if parsed is not None:
            return parsed
    except (TypeError, ValueError):
        pass
    for fmt in ("%Y-%m-%dT%H:%M:%SZ", "%Y-%m-%dT%H:%M:%S%z", "%Y-%m-%d"):
        try:
            parsed = dt.datetime.strptime(value, fmt)
            return parsed.replace(tzinfo=dt.timezone.utc) if parsed.tzinfo is None else parsed
        except ValueError:
            continue
    return None


def dedupe_papers(papers: list[Paper]) -> list[Paper]:
    deduped: list[Paper] = []
    seen: set[str] = set()
    for paper in papers:
        key = (paper.link or paper.title).lower()
        if key in seen:
            continue
        seen.add(key)
        deduped.append(paper)
    deduped.sort(key=lambda paper: paper.published or dt.datetime.min.replace(tzinfo=dt.timezone.utc), reverse=True)
    return deduped


def rank_papers(papers: list[Paper], directions: list[Direction], settings: dict[str, Any]) -> list[dict[str, Any]]:
    ranked: list[dict[str, Any]] = []
    for paper in papers:
        direction_scores = [score_direction(paper, direction, settings) for direction in directions]
        direction_scores = [item for item in direction_scores if item["score"] > 0]
        total = sum(item["score"] for item in direction_scores)
        if is_recent(paper.published, int(settings["lookback_days"])):
            total += float(settings["recent_bonus"])
        ranked.append({"paper": paper, "score": round(total, 2), "directions": direction_scores})

    ranked.sort(key=lambda item: item["score"], reverse=True)
    return ranked


def filter_daily_papers(papers: list[Paper], report_date: str, settings: dict[str, Any]) -> list[Paper]:
    target_date = dt.date.fromisoformat(report_date)
    lookback_days = max(1, int(settings.get("daily_lookback_days", 2)))
    accepted_dates = {target_date - dt.timedelta(days=offset) for offset in range(lookback_days)}
    include_undated = bool(settings.get("daily_include_undated", False))
    filtered: list[Paper] = []
    for paper in papers:
        if paper.published is None:
            if include_undated:
                filtered.append(paper)
            continue
        if paper.published.date() in accepted_dates:
            filtered.append(paper)
    return filtered


def score_direction(paper: Paper, direction: Direction, settings: dict[str, Any]) -> dict[str, Any]:
    title = paper.title.lower()
    summary = paper.summary.lower()
    categories = " ".join(paper.categories).lower()
    matched: dict[str, list[str]] = {"title": [], "summary": [], "categories": []}
    score = 0.0

    if direction.required_keywords and not any(contains_term(title + " " + summary + " " + categories, term) for term in direction.required_keywords):
        return {"name": direction.name, "score": 0.0, "matched": matched}

    for keyword in direction.keywords:
        if contains_term(title, keyword):
            matched["title"].append(keyword)
            score += float(settings["title_weight"])
        if contains_term(summary, keyword):
            matched["summary"].append(keyword)
            score += float(settings["summary_weight"])
        if contains_term(categories, keyword):
            matched["categories"].append(keyword)
            score += float(settings["category_weight"])

    for keyword in direction.exclude_keywords:
        if contains_term(title + " " + summary + " " + categories, keyword):
            score -= float(settings["exclude_penalty"])

    score = max(0.0, score * direction.weight)
    return {"name": direction.name, "score": round(score, 2), "matched": matched}


def contains_term(text: str, term: str) -> bool:
    pattern = r"(?<![\w-])" + re.escape(term.lower()) + r"(?![\w-])"
    return re.search(pattern, text) is not None


def is_recent(published: dt.datetime | None, lookback_days: int) -> bool:
    if published is None:
        return False
    now = dt.datetime.now(tz=published.tzinfo or dt.timezone.utc)
    return (now - published).days <= lookback_days


def render_report(
    report_date: str,
    ranked: list[dict[str, Any]],
    directions: list[Direction],
    settings: dict[str, Any],
    errors: list[str],
) -> str:
    min_score = float(settings["min_score"])
    max_recommendations = int(settings["max_recommendations"])
    recommendations = [item for item in ranked if item["score"] >= min_score][:max_recommendations]
    below = [item for item in ranked if item["score"] < min_score]

    lines = [
        f"# Paper Recommendations - {report_date}",
        "",
        "## Summary",
        "",
        f"- Research directions: {', '.join(direction.name for direction in directions)}",
        f"- Recommendations: {len(recommendations)}",
        f"- Minimum score: {min_score}",
        "",
    ]
    if errors:
        lines.extend(["## Feed Errors", ""])
        lines.extend(f"- {error}" for error in errors)
        lines.append("")

    lines.extend(["## Recommended Papers", ""])
    if not recommendations:
        lines.extend(["No papers met the configured threshold.", ""])
    for index, item in enumerate(recommendations, start=1):
        lines.extend(render_paper(index, item))

    if settings.get("include_below_threshold") and below:
        lines.extend(["## Below Threshold", ""])
        for index, item in enumerate(below[:max_recommendations], start=1):
            paper = item["paper"]
            lines.append(f"{index}. {paper.title} ({item['score']}) - {paper.link}")
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def render_digest(
    report_date: str,
    papers: list[Paper],
    directions: list[Direction],
    settings: dict[str, Any],
    errors: list[str],
) -> str:
    max_candidates = int(settings.get("max_candidates_for_codex", settings["max_items_per_feed"] * 20))
    candidates = papers[:max_candidates]
    lines = [
        f"# Paper Candidate Digest - {report_date}",
        "",
        "This file is an input packet for Codex analysis. Do not treat the order below as a recommendation ranking.",
        "For the final report, Codex should write Chinese paper introductions and Chinese recommendation reasons based on the title and abstract.",
        "",
        "## Research Directions",
        "",
    ]
    for direction in directions:
        lines.append(f"### {direction.name}")
        lines.append("")
        lines.append(f"- Priority weight: {direction.weight}")
        lines.append(f"- Positive signals: {', '.join(direction.keywords)}")
        if direction.required_keywords:
            lines.append(f"- Strong signals: {', '.join(direction.required_keywords)}")
        if direction.exclude_keywords:
            lines.append(f"- Negative signals: {', '.join(direction.exclude_keywords)}")
        lines.append("")

    lines.extend(
        [
            "## Candidate Papers",
            "",
            f"- Candidates: {len(candidates)}",
            f"- Lookback days preference: {settings['lookback_days']}",
            "",
        ]
    )
    if errors:
        lines.extend(["## Feed Errors", ""])
        lines.extend(f"- {error}" for error in errors)
        lines.append("")

    for index, paper in enumerate(candidates, start=1):
        lines.extend(render_digest_paper(index, paper))
    return "\n".join(lines).rstrip() + "\n"


def render_daily_digest(
    report_date: str,
    papers: list[Paper],
    directions: list[Direction],
    settings: dict[str, Any],
    errors: list[str],
    total_fetched: int,
) -> str:
    max_candidates = int(settings.get("max_candidates_for_codex", settings["max_items_per_feed"] * 20))
    candidates = papers[:max_candidates]
    lines = [
        f"# 通信领域科研动态候选包 - {report_date}",
        "",
        "本文件是给 Codex 进行中文科研动态整理的输入候选包。",
        "下面的候选顺序只代表 RSS 抓取和日期排序结果，不代表最终推荐排序。",
        "",
        "Codex 最终整理文档要求：",
        "",
        "- 使用中文。",
        "- 重点判断论文对通信/网络研究的相关性，避免泛化为普通 AI 或信号处理推荐。",
        "- 基于标题和摘要分析每篇论文的重要性、推荐程度和创新点。",
        "- 当摘要信息不足或来源范围较宽时，明确标注不确定性。",
        "",
        "## 日期范围",
        "",
        f"- 报告日期：{report_date}",
        f"- 每日动态窗口：{settings.get('daily_lookback_days', 2)} 天",
        f"- 日期过滤前抓取数量：{total_fetched}",
        f"- 日期过滤后候选数量：{len(candidates)}",
        "",
        "## 研究方向",
        "",
    ]
    for direction in directions:
        lines.append(f"### {direction.name}")
        lines.append("")
        lines.append(f"- 优先级权重：{direction.weight}")
        lines.append(f"- 正向信号：{', '.join(direction.keywords)}")
        if direction.required_keywords:
            lines.append(f"- 强相关信号：{', '.join(direction.required_keywords)}")
        if direction.exclude_keywords:
            lines.append(f"- 排除信号：{', '.join(direction.exclude_keywords)}")
        lines.append("")

    lines.extend(
        [
            "## Codex 最终中文整理文档模板",
            "",
            "Codex 应生成包含以下部分的 Markdown 文档：",
            "",
            "- 今日/昨日科研动态概览：总结值得关注的主题变化。",
            "- 重点推荐：按语义相关性、重要性、创新性和研究可用性排序。",
            "- 每篇论文字段：推荐等级、重要性、创新点、中文简介、推荐理由、相关方向、可能价值、不确定性、来源、链接、日期、作者。",
            "- 按研究方向归纳：Semantic Communications, Multi-Agent Wireless Networks, Wireless Resource Allocation, Reinforcement Learning for Communications.",
            "",
            "## 候选论文",
            "",
            f"- 候选数量：{len(candidates)}",
            "",
        ]
    )
    if errors:
        lines.extend(["## RSS 抓取错误", ""])
        lines.extend(f"- {error}" for error in errors)
        lines.append("")

    if not candidates:
        lines.extend(
            [
                "没有论文落入当前每日动态日期窗口。",
                "如需放宽日期限制，可增大 `settings.daily_lookback_days`，或设置 `settings.daily_include_undated: true`。",
                "",
            ]
        )
    for index, paper in enumerate(candidates, start=1):
        lines.extend(render_digest_paper(index, paper, daily=True, report_date=report_date))
    return "\n".join(lines).rstrip() + "\n"


def render_digest_paper(index: int, paper: Paper, daily: bool = False, report_date: str = "") -> list[str]:
    lines = [
        f"### C{index}. {paper.title}",
        "",
        f"- 来源：{paper.feed_name}",
        f"- 链接：{paper.link or 'N/A'}",
    ]
    if paper.published:
        lines.append(f"- 发布日期：{paper.published.date().isoformat()}")
        if daily and report_date:
            lines.append(f"- 新鲜度：{freshness_label(paper.published.date(), dt.date.fromisoformat(report_date))}")
    if paper.authors:
        lines.append(f"- 作者：{', '.join(paper.authors[:8])}")
    if paper.categories:
        lines.append(f"- 分类：{', '.join(paper.categories[:8])}")
    lines.append("")
    lines.append("摘要：")
    lines.append("")
    lines.append(textwrap.fill(paper.summary or "No abstract available.", width=100))
    lines.append("")
    return lines


def freshness_label(published_date: dt.date, report_date: dt.date) -> str:
    if published_date == report_date:
        return "今日"
    if published_date == report_date - dt.timedelta(days=1):
        return "昨日"
    delta = (report_date - published_date).days
    return f"报告日前 {delta} 天"


def render_paper(index: int, item: dict[str, Any]) -> list[str]:
    paper: Paper = item["paper"]
    lines = [
        f"### {index}. {paper.title}",
        "",
        f"- Score: {item['score']}",
        f"- Source: {paper.feed_name}",
        f"- Link: {paper.link or 'N/A'}",
    ]
    if paper.published:
        lines.append(f"- Published: {paper.published.date().isoformat()}")
    if paper.authors:
        lines.append(f"- Authors: {', '.join(paper.authors[:8])}")
    if paper.categories:
        lines.append(f"- Categories: {', '.join(paper.categories[:8])}")
    lines.extend(["- Matched directions:"])
    for direction in item["directions"]:
        evidence = evidence_text(direction["matched"])
        lines.append(f"  - {direction['name']} ({direction['score']}): {evidence}")
    if paper.summary:
        wrapped = textwrap.fill(paper.summary, width=100)
        lines.extend(["", wrapped, ""])
    else:
        lines.append("")
    return lines


def evidence_text(matched: dict[str, list[str]]) -> str:
    parts = []
    for location, terms in matched.items():
        if terms:
            parts.append(f"{location}={', '.join(sorted(set(terms)))}")
    return "; ".join(parts) if parts else "no keyword evidence"


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except urllib.error.URLError as exc:
        raise SystemExit(f"Network error: {exc}") from exc
