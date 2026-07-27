---
name: paper-rss-recommender
description: Build daily literature recommendation reports from configurable academic journal RSS or Atom feeds and configurable research directions. Use when Codex should directly fetch paper feeds, read candidate titles and abstracts, analyze relevance to research interests, rank papers semantically, and generate a Markdown recommendation document for daily research tracking.
---

# Paper RSS Recommender

## Overview

Use this skill when the user wants Codex to recommend papers from journal RSS/Atom feeds or summarize daily communication-field research dynamics. The bundled script collects candidate papers; Codex performs the final relevance analysis and ranking by reading titles, abstracts, venues, dates, and the configured research directions.

Do not treat keyword scoring as the primary recommendation method. Use keyword ranking only as a fallback when the user explicitly requests deterministic scoring or when there are too many candidates to fit in context.

## Direct Codex Workflow

1. Create or update a config file based on `references/config.example.yaml`.
2. Collect a candidate digest:

```bash
python3 scripts/recommend_papers.py --mode digest --config config.yaml --output candidates.md
```

For daily or yesterday communication-field research dynamics, collect a date-filtered digest:

```bash
python3 scripts/recommend_papers.py --mode daily-digest --config config.yaml --date YYYY-MM-DD --output daily-candidates.md
```

Use `--date` as the report date. The daily digest keeps papers published on the report date and previous day by default, controlled by `settings.daily_lookback_days`.

3. Read the generated candidate digest.
4. Rank papers by semantic fit to the configured research directions, using title and abstract evidence rather than exact keyword counts.
5. Write the final recommendation or daily research-dynamics document as Markdown. Include:
   - Top recommendations, ordered by Codex judgment.
   - Matched research direction(s).
   - A concise Chinese introduction for each paper.
   - A Chinese recommendation reason grounded in the title and abstract.
   - Importance analysis: why the paper is or is not strategically important for communications research.
   - Recommendation level: 强烈推荐 / 推荐 / 可关注 / 暂不推荐.
   - Innovation points: the likely new technical idea, system model, algorithm, dataset, benchmark, theoretical result, or application scenario.
   - Why the paper may matter for the user's research.
   - Any uncertainty or weak evidence.
   - Link, source venue/feed, date, and authors when available.

If the user asks Codex to "直接调用" this skill, run the digest command yourself, read the generated digest, and create the recommendation report. Do not ask the user to manually inspect intermediate files unless network access or missing configuration blocks the task.

## Recommendation Criteria

Prefer papers that show one or more of these signals:

- Direct relevance to a configured direction, not only superficial term overlap.
- Communication/networking context such as wireless networks, 5G/6G, edge networks, spectrum, radio resources, MIMO, RIS, NOMA, semantic communication, or network optimization.
- Methodological relevance to the user's directions, such as multi-agent coordination, reinforcement learning, distributed optimization, task-oriented communication, or resource allocation.
- Freshness within `settings.lookback_days`, unless an older item is unusually central.
- Actionability for research: clear problem, model, benchmark, algorithm, or system insight.

Down-rank papers when the abstract suggests the match is accidental, outside communications, too survey-like for the user's immediate reading goal, or lacks enough abstract detail to judge.

## Configuration

Prefer YAML config files for readability. JSON is also supported. Use these top-level keys:

- `feeds`: Required list of RSS/Atom feeds. Each item needs `url`; `name` is optional.
- `research_directions`: Required list of research directions. Each item needs `name` and `keywords`.
- `settings`: Optional collection and fallback scoring controls.

Read `references/config.example.yaml` when creating a new configuration for the user.

Research direction fields:

- `name`: Human-readable direction label.
- `keywords`: Positive signals that help Codex understand the direction. These are not final ranking rules.
- `required_keywords`: Strong signals that indicate central relevance.
- `exclude_keywords`: Negative signals for likely false positives.
- `weight`: Optional priority multiplier; treat higher weights as user preference.

Useful settings:

- `max_items_per_feed`: Limit fetched entries per feed.
- `max_candidates_for_codex`: Optional cap on digest candidates when many feeds are configured.
- `max_recommendations`: Target number of final recommendations.
- `lookback_days`: Prefer recent items with a published/updated date inside this window.
- `daily_lookback_days`: Used by `--mode daily-digest`; `2` means include report-date and previous-day entries.
- `daily_include_undated`: Used by `--mode daily-digest`; keep `false` for strict daily research dynamics.
- `min_score`, `title_weight`, `summary_weight`, `category_weight`, `recent_bonus`, `exclude_penalty`: Used only by `--mode keyword-rank`.

## Output Shape

Use Chinese for the final Codex-written report unless the user asks for another language. Use this structure:

```markdown
# 论文推荐 - YYYY-MM-DD

## 今日概览

- 候选论文数量、推荐论文数量。
- 今日值得关注的整体趋势或主题。
- 当日/昨日科研动态是否集中在某些主题、方法或应用场景。

## 重点推荐

### 1. Paper Title

- 推荐等级：强烈推荐 / 推荐 / 可关注
- 重要性：高 / 中 / 低，并说明依据。
- 创新点：列出 1-3 个可能创新点，必须来自标题和摘要证据；证据不足时标注“需阅读全文确认”。
- 相关方向：语义通信 / 多智能体 / 资源分配 / 强化学习
- 中文简介：用 2-4 句话说明这篇文章研究什么问题、用了什么方法或场景、可能的贡献是什么。
- 推荐理由：用 2-4 句话解释为什么它与用户研究方向相关，避免只复述关键词。
- 可能价值：说明它对后续选题、方法设计、实验对比或系统建模的启发。
- 不确定性：摘要信息不足、方向匹配较弱或需要阅读全文确认的地方。
- 来源：...
- 链接：...
- 日期：...
- 作者：...

## 按研究方向归纳

### Semantic Communications
...

### Multi-Agent Wireless Networks
...

### Wireless Resource Allocation
...

### Reinforcement Learning for Communications
...
```

## Script Modes

Default Codex-facing mode:

```bash
python3 scripts/recommend_papers.py --mode digest --config config.yaml --output candidates.md
```

Daily research-dynamics mode:

```bash
python3 scripts/recommend_papers.py --mode daily-digest --config config.yaml --date YYYY-MM-DD --output daily-candidates.md
```

Fallback deterministic mode:

```bash
python3 scripts/recommend_papers.py --mode keyword-rank --config config.yaml --output recommendations.md
```

The script intentionally uses Python standard-library modules for RSS/Atom parsing. If PyYAML is installed, YAML parsing is richer; otherwise the script supports the simple YAML shape used by `references/config.example.yaml`.

If network access fails, explain that feed fetching requires internet access and rerun with the environment's approved network path when available.
