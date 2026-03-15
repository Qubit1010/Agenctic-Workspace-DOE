# Daily AI & Business Brief Workflow

## Overview
Automated workflow for generating a curated daily brief of trending AI tech and business news. Searches the web, identifies patterns, and produces an executive-ready report.

## Architecture
Follows the 3-layer architecture:
- **Directive**: [`directives/daily_ai_brief.md`](directives/daily_ai_brief.md) - Instructions and process
- **Orchestration**: You (the AI agent) - Decision making and routing
- **Execution**: [`execution/generate_daily_brief.py`](execution/generate_daily_brief.py) - Deterministic script

## Setup

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure API Keys
Add to your `.env` file:
```bash
# AI Analysis
ANTHROPIC_API_KEY=your_anthropic_key_here

# Web Search
SERPER_API_KEY=your_serper_key_here
```

**Get API Keys:**
- Anthropic: https://console.anthropic.com/
- Serper (free tier available): https://serper.dev/

## Usage

### Run for today:
```bash
python execution/generate_daily_brief.py
```

### Run for a specific date:
```bash
python execution/generate_daily_brief.py --date 2026-02-25
```

## Output
- Generates a markdown file: `daily_brief_YYYY-MM-DD.md`
- Includes:
  - Top trends summary
  - 6-10 categorized news stories with URLs
  - Analyst take (synthesis)
  - One company/tech to watch

## What It Does

1. **Searches** across 6 AI news categories:
   - Models & Research (releases, benchmarks, breakthroughs)
   - Business & Funding (investments, M&A, IPOs)
   - Big Tech Strategy (Google, Microsoft, OpenAI, etc.)
   - Regulation & Policy (AI laws, compliance)
   - Products & Startups (new launches, traction)
   - Enterprise & Consumer (mainstream adoption)

2. **Analyzes** using Claude Opus 4.6:
   - Identifies emerging themes
   - Filters hype from substance
   - Synthesizes key insights

3. **Generates** executive-ready brief:
   - Concise, actionable format
   - Primary sources prioritized
   - URLs included for verification

## Customization

### Modify Search Queries
Edit [`execution/generate_daily_brief.py`](execution/generate_daily_brief.py) line ~70:
```python
search_queries = {
    "models_research": [
        "AI model release benchmark research 2026",
        # Add more queries...
    ],
    # ...
}
```

### Adjust Output Format
Modify the template in the prompt section of the script.

### Add Categories
1. Add category to `search_queries` dict in script
2. Update directive with category description

## Automation Ideas

### Daily Cron Job
```bash
# Add to crontab: Run every day at 8 AM
0 8 * * * cd /path/to/workspace && python execution/generate_daily_brief.py
```

### Modal Webhook
Create a webhook endpoint:
1. Add directive entry to `execution/webhooks.json`
2. Deploy: `modal deploy execution/modal_webhook.py`
3. Trigger via HTTP POST

### Slack Integration
Extend script to post to Slack channel after generation.

## Troubleshooting

### Rate Limits
- Serper: 2,500 free searches/month, then paid
- Claude: Check your Anthropic usage limits

### No Recent News
If searches return stale results:
- Check date filters in `search_web()` function
- Verify Serper API is working
- Try broader search queries

### API Errors
- Verify API keys are set correctly in `.env`
- Check API key permissions and quotas
- Review error messages for specifics

## Files

```
├── directives/
│   └── daily_ai_brief.md          # SOP and instructions
├── execution/
│   └── generate_daily_brief.py     # Main script
├── .env                             # API keys (not committed)
├── requirements.txt                 # Python dependencies
└── daily_brief_YYYY-MM-DD.md       # Output (generated)
```

## Example Output

```markdown
# 📡 AI & Business Daily Brief — February 26, 2026

## 🔥 Top Trends Today
Major AI labs are racing to release multimodal models with enhanced reasoning...

## 📰 Stories to Know

### Models & Research
**Claude 5 Achieves 95% on GPQA** — Anthropic's latest model shows breakthrough...
Source: Anthropic Blog | https://...

[6-10 more stories...]

## 💡 So What? (Analyst Take)
Today's news signals a shift toward...

## 📌 One to Watch
[Company/Tech worth monitoring...]
```

## Support
For issues or enhancements, check the directive file for known edge cases and solutions.
