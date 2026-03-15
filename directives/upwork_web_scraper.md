# Upwork Web Scraper

## Goal
Scrape Upwork job listings for specific search terms, filter jobs from the past 24 hours, score them based on quality indicators, and append to a Google Sheet with duplicate prevention.

## Background
Upwork discontinued their public RSS feeds (HTTP 410). This scraper uses browser automation to fetch job listings directly from Upwork's website.

## Inputs
- **Search Terms**: List of keywords to search (e.g., "n8n", "AI Agent", "Python script")
- **Lookback Period**: Default 24 hours (configurable)
- **Scoring Keywords**: High-value keywords that increase star rating

## Tools
- `execution/upwork_web_scraper.py` - Playwright-based web scraper with scoring engine

## Outputs
- **Google Sheet** with columns:
  - Date Posted
  - Job Title
  - Link (clickable)
  - Star Rating (★★★★☆ format)
  - Budget/Hourly Info
  - Category (Search Term)
  - Client Info (payment verified, spending history, location)

## Star Rating Algorithm (1-5 stars)
- **+1 Star**: Payment Verified found
- **+1 Star**: Client has spending history ($k+ patterns)
- **+1 Star**: Budget > threshold (e.g., >$100 or hourly >$20)
- **+1 Star**: Contains high-value keywords (urgent, long-term, etc.)
- **-1 Star**: Contains "entry level" or similar negative indicators

## Configuration
Edit the script header to configure:
```python
SEARCH_TERMS = ["n8n", "AI Agent", "Python script"]
LOOKBACK_HOURS = 24
HIGH_VALUE_KEYWORDS = ["urgent", "long term", "ongoing", "experienced"]
BUDGET_THRESHOLD = 100
HOURLY_THRESHOLD = 20
GOOGLE_SHEET_ID = "your-sheet-id-here"
```

## Process Flow
1. Launch headless browser with Playwright
2. For each search term:
   - Navigate to Upwork search page
   - Extract job cards from the page
   - Parse job details (title, budget, client info, date)
3. Filter jobs posted within lookback period
4. Calculate star rating for each job
5. Check for duplicates in Google Sheet (by URL)
6. Append new jobs to sheet
7. Close browser

## Upwork URL Structure
```
https://www.upwork.com/nx/search/jobs/?q={search_term}&sort=recency
```

## Edge Cases
- **Cloudflare/Bot Protection**: Use stealth mode and realistic user agent
- **Pagination**: Handle multiple pages if needed
- **Loading states**: Wait for dynamic content to load
- **Rate limiting**: Add delays between searches
- **Login walls**: Handle without authentication (public jobs only)
- **Duplicate jobs**: Check existing URLs before inserting
- **Missing fields**: Handle jobs with incomplete data gracefully

## Dependencies
- `playwright` - Browser automation
- `beautifulsoup4` - HTML parsing
- `google-api-python-client` - Google Sheets integration

## Testing
Run manually: `python execution/upwork_web_scraper.py`

## Learnings
- Upwork RSS feeds are deprecated (HTTP 410 Gone as of Feb 2026)
- Web scraping is necessary for automated monitoring
- Playwright is more reliable than Selenium for modern SPAs
- Headless mode works for public job searches (no login required)
