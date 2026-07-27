# Paper RSS Recommender

面向通信领域论文 RSS/Atom 订阅的 Codex skill。它可以从配置的期刊、会议或预印本 RSS 源中抓取最新论文候选，由 Codex 基于标题和摘要进行语义分析，并生成中文论文推荐或每日科研动态整理文档。

当前默认研究方向聚焦：

- 语义通信
- 多智能体无线网络
- 无线资源分配
- 通信领域强化学习

## 功能

- 从可配置 RSS/Atom 源抓取论文条目。
- 支持通信领域期刊和 arXiv 类订阅源。
- 支持当日/昨日科研动态候选筛选。
- 支持由 Codex 生成中文整理文档。
- 输出内容包括推荐等级、重要性、创新点、中文简介、推荐理由、可能价值和不确定性。
- 支持 fallback 的关键词排序模式，但默认推荐由 Codex 基于标题和摘要语义判断。

## 目录结构

```text
paper-rss-recommender/
├── SKILL.md
├── README.md
├── agents/
│   └── openai.yaml
├── references/
│   └── config.example.yaml
└── scripts/
    └── recommend_papers.py
```

建议上传 GitHub 时只保留上述核心文件。生成的候选包和推荐报告属于运行输出，可以不提交。

## 安装

### 方式一：复制到 Codex skills 目录

```bash
mkdir -p ~/.codex/skills
cp -R paper-rss-recommender ~/.codex/skills/
```

然后重启 VS Code/Codex。

### 方式二：从 GitHub 克隆后安装

```bash
git clone <your-repo-url>
mkdir -p ~/.codex/skills
cp -R <repo-name>/paper-rss-recommender ~/.codex/skills/
```

如果你的仓库根目录本身就是 `paper-rss-recommender`，则使用：

```bash
git clone <your-repo-url> paper-rss-recommender
mkdir -p ~/.codex/skills
cp -R paper-rss-recommender ~/.codex/skills/
```

## 依赖

脚本主要使用 Python 标准库。

可选依赖：

```bash
pip install pyyaml
```

没有 PyYAML 时，脚本仍支持 `references/config.example.yaml` 这种简单 YAML 结构。

## 配置

默认配置位于：

```text
references/config.example.yaml
```

你可以复制一份作为自己的配置：

```bash
cp ~/.codex/skills/paper-rss-recommender/references/config.example.yaml config.yaml
```

配置主要包含：

- `feeds`：RSS/Atom 源列表。
- `research_directions`：研究方向、关键词、排除词和权重。
- `settings`：抓取数量、推荐数量、每日窗口等参数。

每日科研动态相关参数：

```yaml
settings:
  daily_lookback_days: 2
  daily_include_undated: false
```

含义：

- `daily_lookback_days: 2` 表示包含报告日期当天和前一天。
- `daily_include_undated: false` 表示无日期论文不会进入严格每日动态。

如果 RSS 源更新不频繁，可以把 `daily_lookback_days` 调大，例如 `7`。

## Codex 使用方式

安装后，可以直接在 Codex 中说：

```text
使用 paper-rss-recommender 生成今天通信领域科研动态，输出中文整理文档。
```

或者：

```text
用 paper-rss-recommender 从 RSS 中推荐最近通信领域论文，重点关注语义通信、多智能体、资源分配和强化学习。
```

Codex 应执行的标准流程是：

1. 使用脚本抓取候选论文。
2. 读取候选包。
3. 基于标题和摘要做语义判断。
4. 生成中文 Markdown 整理文档。

## 命令行使用

在 skill 目录下运行：

```bash
python3 scripts/recommend_papers.py \
  --mode daily-digest \
  --config references/config.example.yaml \
  --date 2026-07-27 \
  --output daily-candidates-2026-07-27.md
```

如果从任意目录调用已安装版本：

```bash
python3 ~/.codex/skills/paper-rss-recommender/scripts/recommend_papers.py \
  --mode daily-digest \
  --config ~/.codex/skills/paper-rss-recommender/references/config.example.yaml \
  --date 2026-07-27 \
  --output daily-candidates-2026-07-27.md
```

常用模式：

```bash
# 生成供 Codex 分析的普通候选包
python3 scripts/recommend_papers.py --mode digest --config references/config.example.yaml --output candidates.md

# 生成当日/昨日科研动态候选包
python3 scripts/recommend_papers.py --mode daily-digest --config references/config.example.yaml --output daily-candidates.md

# 关键词排序 fallback，不作为默认推荐方式
python3 scripts/recommend_papers.py --mode keyword-rank --config references/config.example.yaml --output keyword-rank.md
```

## 输出文档要求

最终中文整理文档建议包含：

```markdown
# 通信领域科研动态整理 - YYYY-MM-DD

## 今日/昨日动态概览

## 重点推荐

### 1. Paper Title

- 推荐等级：强烈推荐 / 推荐 / 可关注 / 暂不推荐
- 重要性：高 / 中 / 低，并说明依据
- 创新点：1-3 个，必须来自标题和摘要证据
- 相关方向：语义通信 / 多智能体 / 资源分配 / 强化学习
- 中文简介：
- 推荐理由：
- 可能价值：
- 不确定性：
- 来源：
- 链接：
- 日期：
- 作者：

## 按研究方向归纳
```

## 注意事项

- RSS 源不一定每天更新。如果严格每日窗口没有候选，脚本会正常输出 0 篇候选。
- IEEE RSS 的条目日期可能晚于实际在线发表节奏，建议结合 `daily_lookback_days` 调整窗口。
- 不要把关键词分数当作最终推荐依据。默认应由 Codex 阅读标题和摘要后判断重要性和推荐程度。
- 如果抓取失败，通常是网络、代理或 RSS 源变更导致，需要先确认网络可访问性。

## 建议的 `.gitignore`

```gitignore
__pycache__/
*.pyc
candidates-*.md
daily-candidates-*.md
daily-research-brief-*.md
keyword-rank-*.md
recommendations-*.md
```

这些文件通常是运行输出，不建议提交到分享仓库。

## License

如果你计划公开分享，建议在仓库中添加一个明确的开源许可证，例如 MIT License。
