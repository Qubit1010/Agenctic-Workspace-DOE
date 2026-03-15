# Upwork RSS Feed Tracker

## Goal
Monitor specific Upwork search terms via RSS feeds, filter jobs from the past 24 hours, score them based on quality indicators, and append to a Google Sheet with duplicate prevention.

## Inputs
- **RSS Feed URLs**: List of Upwork RSS feed URLs for specific search terms (e.g., "n8n", "AI Agent", "Python script")
- **Lookback Period**: Default 24 hours (configurable)
- **Scoring Keywords**: High-value keywords that increase star rating

## Tools
- `execution/upwork_rss_tracker.py` - Main RSS parser and scoring engine

## Outputs
- **Google Sheet** with columns:
  - Date Posted
  - Job Title
  - Link (clickable)
  - Star Rating (★★★★☆ format)
  - Budget/Hourly Info
  - Category (Search Term)
  - Client Info (parsed details)

## Star Rating Algorithm (1-5 stars)
- **+1 Star**: Payment Verified found
- **+1 Star**: Client has spending history ($k+ patterns)
- **+1 Star**: Budget > threshold (e.g., >$100 or hourly >$20)
- **+1 Star**: Contains high-value keywords (urgent, long-term, etc.)
- **-1 Star**: Contains "entry level" or "unverified"

## Configuration
Edit the script header to configure:
```python
RSS_FEEDS = [
    {"url": "https://www.upwork.com/ab/feed/jobs/rss?...", "term": "n8n"},
    {"url": "https://www.upwork.com/ab/feed/jobs/rss?...", "term": "AI Agent"},
]
LOOKBACK_HOURS = 24
HIGH_VALUE_KEYWORDS = ["urgent", "long term", "ongoing", "experienced"]
BUDGET_THRESHOLD = 100
HOURLY_THRESHOLD = 20
GOOGLE_SHEET_ID = "your-sheet-id-here"
```

## Process Flow
1. Fetch RSS feeds for each search term
2. Parse XML and extract job details from description HTML
3. Filter jobs posted within lookback period
4. Calculate star rating for each job
5. Check for duplicates in Google Sheet (by URL)
6. Append new jobs to sheet

## Edge Cases
- **Duplicate jobs**: Check existing URLs before inserting
- **Missing fields**: Handle jobs with incomplete data gracefully
- **Rate limits**: Upwork RSS is public, no auth needed
- **Date parsing**: Handle various date formats from RSS feeds
- **HTML parsing**: Extract structured data from description field

## Upwork RSS Feed URL Format
Upwork RSS feeds follow this pattern:
```
https://www.upwork.com/ab/feed/jobs/rss?q=[search_term]&sort=recency
```

Example for "python script":
```
https://www.upwork.com/ab/feed/jobs/rss?q=python%20script&sort=recency
```

## Testing
Run manually: `python execution/upwork_rss_tracker.py`

## Learnings
- Upwork RSS description field contains HTML with structured client info
- Date format in RSS: typically RFC 2822 format
- Duplicate prevention is critical to avoid spam
