#!/usr/bin/env python3
"""
Daily AI & Business Brief Generator

Searches for trending AI news, analyzes patterns, and generates a formatted daily brief.
Uses Serper API for web search and Claude for analysis and formatting.
"""

import os
import sys
import json
from datetime import datetime, timedelta
from pathlib import Path
import requests
from anthropic import Anthropic
from dotenv import load_dotenv

# Fix Windows console encoding for emojis
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

# Load environment variables
load_dotenv()


def search_web(query, num_results=10):
    """
    Search the web using Serper API.

    Args:
        query: Search query string
        num_results: Number of results to return

    Returns:
        list: Search results with title, link, snippet, date
    """
    api_key = os.getenv("SERPER_API_KEY")
    if not api_key:
        raise ValueError("SERPER_API_KEY not found in environment variables. Get one at https://serper.dev")

    url = "https://google.serper.dev/search"

    # Add date filter for recent results
    payload = json.dumps({
        "q": query,
        "num": num_results,
        "tbs": "qdr:d"  # Filter to last day
    })

    headers = {
        'X-API-KEY': api_key,
        'Content-Type': 'application/json'
    }

    try:
        response = requests.post(url, headers=headers, data=payload, timeout=10)
        response.raise_for_status()
        data = response.json()

        results = []
        if 'organic' in data:
            for item in data['organic']:
                results.append({
                    'title': item.get('title', ''),
                    'link': item.get('link', ''),
                    'snippet': item.get('snippet', ''),
                    'date': item.get('date', '')
                })

        return results
    except Exception as e:
        print(f"⚠️  Search error for '{query}': {str(e)}")
        return []


def gather_ai_news():
    """
    Execute multiple targeted searches to gather AI news across categories.

    Returns:
        dict: Categorized search results
    """
    search_queries = {
        "models_research": [
            "AI model release benchmark research 2026",
            "large language model breakthrough paper",
        ],
        "business_funding": [
            "AI startup funding acquisition IPO",
            "artificial intelligence company investment",
        ],
        "big_tech": [
            "OpenAI Google Microsoft AI news",
            "Anthropic Meta Apple Amazon AI strategy",
        ],
        "regulation_policy": [
            "AI regulation policy government",
            "artificial intelligence law compliance",
        ],
        "products_startups": [
            "AI product launch startup",
            "new AI tool application release",
        ],
        "enterprise_consumer": [
            "enterprise AI adoption use case",
            "consumer AI product mainstream",
        ]
    }

    all_results = {}

    for category, queries in search_queries.items():
        print(f"🔎 Searching: {category.replace('_', ' ').title()}...")
        category_results = []

        for query in queries:
            results = search_web(query, num_results=5)
            category_results.extend(results)

        # Deduplicate by URL
        seen_urls = set()
        unique_results = []
        for result in category_results:
            if result['link'] not in seen_urls:
                seen_urls.add(result['link'])
                unique_results.append(result)

        all_results[category] = unique_results
        print(f"   Found {len(unique_results)} unique stories")

    return all_results


def generate_daily_brief(date_str=None):
    """
    Generate a daily AI & business brief for the specified date.

    Args:
        date_str: Optional date string in YYYY-MM-DD format. Defaults to today.

    Returns:
        str: Path to the generated brief file
    """
    # Initialize Anthropic client
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        raise ValueError("ANTHROPIC_API_KEY not found in environment variables")

    client = Anthropic(api_key=api_key)

    # Determine date
    if date_str is None:
        date_obj = datetime.now()
        date_str = date_obj.strftime("%Y-%m-%d")
    else:
        date_obj = datetime.strptime(date_str, "%Y-%m-%d")

    date_formatted = date_obj.strftime("%B %d, %Y")

    print(f"\n🔍 Generating AI & Business Daily Brief for {date_formatted}...")
    print("="*60)

    # Gather news from multiple searches
    print("\n📡 Gathering AI news across categories...")
    news_results = gather_ai_news()

    # Count total stories
    total_stories = sum(len(stories) for stories in news_results.values())
    print(f"\n✅ Collected {total_stories} stories across {len(news_results)} categories")

    # Format search results for Claude
    search_context = "# Search Results by Category\n\n"
    for category, results in news_results.items():
        if results:
            search_context += f"## {category.replace('_', ' ').title()}\n\n"
            for i, result in enumerate(results[:10], 1):  # Limit to top 10 per category
                search_context += f"{i}. **{result['title']}**\n"
                search_context += f"   URL: {result['link']}\n"
                search_context += f"   {result['snippet']}\n"
                if result.get('date'):
                    search_context += f"   Date: {result['date']}\n"
                search_context += "\n"

    # Construct analysis prompt for Claude
    prompt = f"""You are an expert research analyst and news curator specializing in AI technology and business.

Today's date is {date_formatted}.

I've gathered AI news stories from the last 24 hours across multiple categories. Your task is to analyze these stories, identify emerging themes, and produce a professional daily brief for executives and investors.

{search_context}

## Your Task:
Analyze the above search results and generate a daily brief using this EXACT template.

CRITICAL: You MUST include at least 12-15 stories in the "Stories to Know" section. This is a hard requirement. Do not include fewer than 12 stories.

---
# 📡 AI & Business Daily Brief — {date_formatted}

## 🔥 Top Trends Today
[2–3 sentence summary of the biggest narrative(s) emerging across these stories]

## 📰 Stories to Know

### Models & Research
**[Headline]** — [1–2 sentence summary. Why it matters.]
Source: [Publication] | [URL]

**[Headline]** — [1–2 sentence summary. Why it matters.]
Source: [Publication] | [URL]

### Business & Funding
**[Headline]** — [1–2 sentence summary. Why it matters.]
Source: [Publication] | [URL]

**[Headline]** — [1–2 sentence summary. Why it matters.]
Source: [Publication] | [URL]

### Big Tech Strategy
**[Headline]** — [1–2 sentence summary. Why it matters.]
Source: [Publication] | [URL]

**[Headline]** — [1–2 sentence summary. Why it matters.]
Source: [Publication] | [URL]

### Regulation & Policy
**[Headline]** — [1–2 sentence summary. Why it matters.]
Source: [Publication] | [URL]

**[Headline]** — [1–2 sentence summary. Why it matters.]
Source: [Publication] | [URL]

### Products & Startups
**[Headline]** — [1–2 sentence summary. Why it matters.]
Source: [Publication] | [URL]

**[Headline]** — [1–2 sentence summary. Why it matters.]
Source: [Publication] | [URL]

### Enterprise & Consumer
**[Headline]** — [1–2 sentence summary. Why it matters.]
Source: [Publication] | [URL]

**[Headline]** — [1–2 sentence summary. Why it matters.]
Source: [Publication] | [URL]

[Continue with additional stories to reach 12-15 total. Include 2-3 stories per category.]

## 💡 So What? (Analyst Take)
[3–5 sentences synthesizing today's news into one key insight: what does this tell us about where AI is heading?]

## 📌 One to Watch
[One company, person, or technology worth monitoring based on today's news, and why.]

---

## Guidelines:
- MANDATORY: Include 12-15 stories minimum (2-3 per category)
- Use actual URLs from the search results above
- Select the most significant, substantive stories (skip pure hype)
- Ensure stories span all categories
- Be concise and executive-ready (every word must earn its place)
- If a story seems like hype with no substance, skip it or label [HYPE WATCH]
- Identify 3-5 emerging themes in your Top Trends and Analyst Take

Generate the brief now with at least 12 stories."""

    try:
        # Call Claude for analysis with streaming
        print("\n🤖 Analyzing news and generating brief with Claude Opus 4.6...")

        brief_content = ""
        with client.messages.stream(
            model="claude-opus-4-20250514",  # Use Opus 4.5 as specified in CLAUDE.md
            max_tokens=16000,
            temperature=1.0,
            messages=[{
                "role": "user",
                "content": prompt
            }]
        ) as stream:
            for text in stream.text_stream:
                brief_content += text
                print(".", end="", flush=True)  # Show progress

        print()  # New line after streaming

        # Save to file
        output_filename = f"daily_brief_{date_str}.md"
        output_path = Path.cwd() / output_filename

        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(brief_content)

        print(f"\n✅ Brief generated successfully!")
        print(f"📄 Saved to: {output_path}")

        # Print a preview
        print("\n" + "="*60)
        print("PREVIEW:")
        print("="*60)
        lines = brief_content.split('\n')
        preview_lines = lines[:30] if len(lines) > 30 else lines
        print('\n'.join(preview_lines))
        if len(lines) > 30:
            print(f"\n... ({len(lines) - 30} more lines) ...")
        print("="*60 + "\n")

        return str(output_path)

    except Exception as e:
        print(f"❌ Error generating brief: {str(e)}")
        raise


def main():
    """Main entry point for the script."""
    import argparse

    parser = argparse.ArgumentParser(
        description="Generate a daily AI & business news brief"
    )
    parser.add_argument(
        "--date",
        type=str,
        help="Date for the brief in YYYY-MM-DD format (defaults to today)",
        default=None
    )

    args = parser.parse_args()

    try:
        output_path = generate_daily_brief(args.date)
        print(f"\n✨ Done! Brief available at: {output_path}")
        return 0
    except Exception as e:
        print(f"\n💥 Failed: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
