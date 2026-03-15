# Daily AI & Business Brief

## Purpose
Generate a curated daily brief of trending AI tech and business news, identifying patterns and producing actionable insights for executives and investors.

## Setup Requirements
- `ANTHROPIC_API_KEY` in `.env` (for Claude analysis)
- `SERPER_API_KEY` in `.env` (for web search - get free key at https://serper.dev)
- Python packages: `anthropic`, `requests`, `python-dotenv`

## Inputs
- Date (defaults to today)
- Optional: custom date range or specific topics to emphasize

## Process

### 1. Search for Trending Stories (Last 24 Hours)
Cast a wide net across these categories:
- **Models & Research**: AI model releases, benchmarks, research breakthroughs
- **Business & Funding**: Company funding, M&A, IPOs, major business moves
- **Big Tech Strategy**: Google, Microsoft, OpenAI, Meta, Apple, Amazon AI initiatives
- **Regulation & Policy**: AI regulation, policy changes, government actions
- **Startups & Products**: New AI product launches, startups gaining traction
- **Enterprise & Consumer**: AI use cases going mainstream

**Search queries to run:**
- "AI model release OR benchmark OR research breakthrough" (last 24h)
- "AI startup funding OR acquisition OR IPO" (last 24h)
- "OpenAI OR Anthropic OR Google AI OR Microsoft AI news" (last 24h)
- "AI regulation OR policy OR government" (last 24h)
- "AI product launch OR enterprise AI" (last 24h)

### 2. Filter and Analyze
- Prioritize primary sources (official blogs, SEC filings, original reporting)
- Flag stories older than 24 hours
- Skip hype-only content or label as [HYPE WATCH]
- Identify recurring themes across multiple sources

### 3. Identify 3-5 Emerging Themes
Group stories into narratives. Ask:
- What topics appear across multiple sources?
- What signals industry direction shifts?
- What would smart investors/operators want to know?

### 4. Generate Formatted Brief

**Template:**
```markdown
# 📡 AI & Business Daily Brief — [Date]

## 🔥 Top Trends Today
[2–3 sentence summary of biggest narrative(s)]

## 📰 Stories to Know

### [Category: e.g., Models & Research]
**[Headline]** — [1–2 sentence summary. Why it matters.]
Source: [Publication] | [URL]

### [Category: e.g., Business & Funding]
**[Headline]** — [1–2 sentence summary. Why it matters.]
Source: [Publication] | [URL]

[12–15 total stories across categories]

## 💡 So What? (Analyst Take)
[3–5 sentences synthesizing the day's news into one insight]

## 📌 One to Watch
[One company/person/technology worth watching based on today's news, and why]
```

## Tools to Use
- `execution/generate_daily_brief.py` - Main script for searching, analyzing, and generating brief

## Outputs
- Markdown file: `daily_brief_YYYY-MM-DD.md` in current directory
- Console summary of stories found and themes identified

## Quality Standards
- **Recency**: Prioritize last 24 hours, flag anything older
- **Accuracy**: Never fabricate URLs or quotes. If unsure, say so.
- **Conciseness**: Every word should earn its place (executive audience)
- **Substance**: Skip hype-only stories or clearly label them
- **Sources**: Prefer primary sources over aggregators

## Edge Cases
- **No significant news**: Still produce brief noting quiet day, mention minor updates
- **Major breaking news**: Lead with it in Top Trends, may dominate multiple categories
- **Duplicate stories**: Cross-reference sources, use most authoritative/detailed version
- **Paywall sources**: Note if full access unavailable, use available information
- **API rate limits**: Space out searches with delays, cache results

## Success Metrics
- All stories from last 24 hours
- 6-10 high-quality stories across categories
- Clear thematic synthesis in "So What?" section
- No fabricated information
- File generated successfully

## Common Issues & Fixes
- **Stale news appearing**: Tighten time filters, cross-check publication dates
- **Too much noise**: Increase filtering threshold, focus on authoritative sources
- **Missing category**: Some days lack certain story types—that's normal
- **API timeouts**: Implement retry logic with exponential backoff
