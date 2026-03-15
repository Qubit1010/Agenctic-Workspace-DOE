# LinkedIn Profile Scraper

## Goal
Search and scrape LinkedIn profiles based on filters (designation, location, industry, etc.) and export results to Google Sheets with configurable result limits.

## Background
LinkedIn is a professional networking platform with 900M+ users. This scraper enables targeted lead generation and market research by extracting profile data based on search criteria.

## Inputs
- **Designation/Job Title**: Target roles (e.g., "CEO", "CTO", "VP of Sales")
- **Location**: Geographic filter (e.g., "United States", "New York", "San Francisco")
- **Industry**: Industry sector (e.g., "Technology", "Healthcare", "Finance")
- **Company Size**: Optional filter (e.g., "1-10", "11-50", "51-200", "201-500", "501+")
- **Max Results**: Number of profiles to scrape (default: 50)
- **Keywords**: Additional keywords to refine search

## Tools
- `execution/scrape_linkedin.py` - LinkedIn profile scraper with configurable filters

## Outputs
- **Google Sheet** with columns:
  - Full Name
  - Headline/Current Position
  - Location
  - Profile URL
  - Company
  - Industry
  - Connection Degree (1st, 2nd, 3rd)
  - Profile Summary (first 200 chars)
  - Experience Count
  - Education

## Scraping Methods
The script supports multiple approaches (in order of preference):

### Method 1: LinkedIn API (Recommended but requires access)
- Official API with proper authentication
- Rate limits: 100 requests per day (free tier)
- Requires LinkedIn Developer account and app approval

### Method 2: Third-Party API (Proxycurl, ScraperAPI)
- Commercial services with LinkedIn data access
- Costs ~$0.01-0.05 per profile
- Reliable and legal
- No risk of account ban

### Method 3: Browser Automation (Fallback)
- Uses Playwright with logged-in session
- Requires valid LinkedIn credentials
- Risk of account restrictions
- Slower but more flexible

## Configuration
Edit the script or pass via command line:
```python
SEARCH_CONFIG = {
    "designation": "CEO",
    "location": "United States",
    "industry": "Technology",
    "company_size": "51-200",  # Optional
    "keywords": "AI, startup, founder",  # Optional
    "max_results": 50
}

# Method selection
SCRAPING_METHOD = "proxycurl"  # Options: "linkedin_api", "proxycurl", "browser"

# API Keys (store in .env)
PROXYCURL_API_KEY = "your_key_here"
LINKEDIN_EMAIL = "your_email"  # For browser method
LINKEDIN_PASSWORD = "your_password"  # For browser method

# Google Sheet
GOOGLE_SHEET_ID = "your_sheet_id"
SHEET_NAME = "LinkedIn Leads"
```

## Process Flow
1. Parse search configuration
2. Authenticate/Initialize scraping method
3. Build LinkedIn search query with filters
4. Execute search and collect profile URLs
5. For each profile:
   - Extract profile data (name, title, company, etc.)
   - Apply rate limiting
   - Handle errors and retries
6. Deduplicate results
7. Export to Google Sheets
8. Generate summary report

## LinkedIn Search URL Structure
```
https://www.linkedin.com/search/results/people/?
  keywords={query}
  &geoUrn={location_id}
  &industry={industry_id}
  &currentCompany={company_id}
  &title={job_title}
```

## Rate Limiting & Best Practices
- **LinkedIn API**: 100 requests/day (free), 500+/day (paid)
- **Proxycurl**: Rate limit per plan (typically 300/min)
- **Browser Automation**:
  - Max 50 requests per hour
  - Random delays (3-8 seconds between requests)
  - Human-like behavior (scrolling, mouse movements)
  - Session cookies saved and reused

## Edge Cases
- **Login Required**: Handle LinkedIn login walls for browser method
- **Connection Required**: Some profiles require connection to view details
- **Premium Profiles**: Extract what's publicly available
- **Rate Limits**: Implement exponential backoff and retry logic
- **CAPTCHA**: Use headless=False to solve manually if encountered
- **Duplicate Profiles**: Check existing sheet data before adding
- **Missing Fields**: Handle profiles with incomplete data
- **Account Restrictions**: Stop scraping if account warning detected

## Data Privacy & Compliance
- Only scrape publicly available data
- Comply with LinkedIn ToS (preferably use official API or licensed services)
- Do not store sensitive personal information
- Respect robots.txt and rate limits
- Include opt-out mechanism for data subjects (GDPR compliance)

## Dependencies
- `playwright` - Browser automation (if using browser method)
- `requests` - HTTP requests for API methods
- `google-api-python-client` - Google Sheets integration
- `python-dotenv` - Environment variable management
- `beautifulsoup4` - HTML parsing
- `pandas` - Data manipulation

## Setup Instructions

### For Proxycurl (Recommended):
1. Sign up at https://nubela.co/proxycurl/
2. Get API key from dashboard
3. Add to `.env`: `PROXYCURL_API_KEY=your_key`
4. Pricing: ~$99/month for 10K credits

### For Browser Automation:
1. Install Playwright: `pip install playwright`
2. Install browsers: `playwright install chromium`
3. Add LinkedIn credentials to `.env`
4. Run with `HEADLESS=False` first time to handle login

### For LinkedIn API:
1. Create LinkedIn Developer account
2. Create an app at https://www.linkedin.com/developers/
3. Request API access (requires verification)
4. Add credentials to `.env`

## Testing
```bash
# Test with small result set
python execution/scrape_linkedin.py --designation "CEO" --location "USA" --max-results 5

# Dry run (no scraping, just show search URL)
python execution/scrape_linkedin.py --dry-run

# Use specific method
python execution/scrape_linkedin.py --method proxycurl --designation "CTO" --industry "Tech"
```

## Cost Estimates
- **LinkedIn API**: Free tier limited, paid ~$500+/month
- **Proxycurl**: ~$0.02 per profile (100 profiles = $2)
- **ScraperAPI**: ~$0.05 per profile (100 profiles = $5)
- **Browser Automation**: Free but risks account ban

## Learnings
- (This section will be updated as we encounter issues and learn from them)
