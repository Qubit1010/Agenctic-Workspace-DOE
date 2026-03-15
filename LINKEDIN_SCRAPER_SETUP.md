# LinkedIn Scraper - Setup & Usage Guide

## Overview
This scraper extracts LinkedIn profiles based on search criteria (designation, location, industry, etc.) and exports to Google Sheets.

## Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
playwright install chromium
```

### 2. Choose Your Scraping Method

#### **Option A: Proxycurl API (Recommended)**
✅ Most reliable and legal
✅ No risk of account ban
✅ Fast and accurate
❌ Costs ~$0.02 per profile

**Setup:**
1. Sign up at [Proxycurl](https://nubela.co/proxycurl/)
2. Get your API key from the dashboard
3. Add to `.env`:
   ```
   PROXYCURL_API_KEY=your_api_key_here
   LINKEDIN_SCRAPING_METHOD=proxycurl
   ```

**Pricing:**
- Free tier: 10 credits (10 profiles)
- Starter: $99/month (10,000 credits)
- Growth: $299/month (50,000 credits)

#### **Option B: Browser Automation (Free but Risky)**
⚠️ Risk of account restrictions
⚠️ Slower (2-3 seconds per profile)
✅ Free

**Setup:**
1. Add LinkedIn credentials to `.env`:
   ```
   LINKEDIN_EMAIL=your_email@example.com
   LINKEDIN_PASSWORD=your_password
   LINKEDIN_SCRAPING_METHOD=browser
   ```
2. First run will be non-headless so you can handle CAPTCHA if needed

### 3. Set Up Google Sheets

#### Create a Google Sheet
1. Go to [Google Sheets](https://sheets.google.com)
2. Create a new sheet
3. Copy the Sheet ID from the URL:
   ```
   https://docs.google.com/spreadsheets/d/[SHEET_ID]/edit
   ```

#### Configure Google Sheets API
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project (or select existing)
3. Enable "Google Sheets API"
4. Create OAuth 2.0 credentials:
   - Application type: Desktop app
   - Download `credentials.json`
5. Place `credentials.json` in the project root directory

#### Update .env
```
LINKEDIN_SHEET_ID=your_sheet_id_here
```

## Usage

### Basic Usage
```bash
# Scrape CEOs in US Tech industry (50 results)
python execution/scrape_linkedin.py --designation "CEO" --location "United States" --industry "Technology" --max-results 50
```

### Advanced Examples

```bash
# CTOs in UK fintech space
python execution/scrape_linkedin.py --designation "CTO" --location "United Kingdom" --industry "Financial Services" --keywords "fintech, blockchain" --max-results 100

# VPs of Sales in US healthcare
python execution/scrape_linkedin.py --designation "VP of Sales" --location "USA" --industry "Healthcare" --max-results 30

# Machine Learning Engineers in San Francisco
python execution/scrape_linkedin.py --designation "Machine Learning Engineer" --location "San Francisco" --keywords "AI, deep learning" --max-results 75

# Test configuration without scraping
python execution/scrape_linkedin.py --designation "CEO" --dry-run

# Force browser method
python execution/scrape_linkedin.py --designation "CEO" --method browser --max-results 10
```

### Command Line Arguments

| Argument | Description | Example |
|----------|-------------|---------|
| `--designation` | Job title/role to search | `"CEO"`, `"CTO"`, `"VP of Sales"` |
| `--location` | Geographic location | `"United States"`, `"London"`, `"Singapore"` |
| `--industry` | Industry sector | `"Technology"`, `"Healthcare"`, `"Finance"` |
| `--keywords` | Additional search keywords | `"AI, startup, remote"` |
| `--max-results` | Number of profiles to scrape | `50` (default), `100`, `500` |
| `--method` | Scraping method | `proxycurl` (default), `browser` |
| `--dry-run` | Test without scraping | N/A |

## Output

The scraper creates a Google Sheet with the following columns:

| Column | Description |
|--------|-------------|
| **Full Name** | Person's name |
| **Headline** | Current job title/headline |
| **Location** | City, Country |
| **Profile URL** | LinkedIn profile link (clickable) |
| **Company** | Current company |
| **Industry** | Industry sector |
| **Connection** | Connection degree (1st, 2nd, 3rd) |
| **Summary** | Profile summary (first 200 chars) |
| **Experience Count** | Number of job experiences |
| **Education** | Latest education institution |
| **Scraped Date** | When the data was collected |

## Configuration

### Edit Default Settings
Open `execution/scrape_linkedin.py` and modify:

```python
DEFAULT_CONFIG = {
    "designation": "CEO",
    "location": "United States",
    "industry": "Technology",
    "company_size": "51-200",  # Optional
    "keywords": None,
    "max_results": 50
}
```

### Company Size Options
- `"1-10"` - Startup/small
- `"11-50"` - Small business
- `"51-200"` - Mid-size
- `"201-500"` - Large
- `"501+"` - Enterprise

## Cost Estimates

### Proxycurl Method
- 50 profiles: ~$1.00
- 100 profiles: ~$2.00
- 500 profiles: ~$10.00
- 1,000 profiles: ~$20.00

### Browser Method
- Free (but risks account restrictions)
- Time cost: ~2-3 seconds per profile

## Best Practices

### Rate Limiting
- Proxycurl: 300 requests/min (no need to worry)
- Browser: Max 50 profiles per hour recommended

### Avoiding Account Restrictions (Browser Method)
1. Use realistic delays (already implemented)
2. Don't scrape more than 100 profiles per day
3. Vary your search patterns
4. Don't run during odd hours (2am-6am)
5. Consider using a separate "burner" LinkedIn account

### Data Quality
- Proxycurl: 95%+ accuracy
- Browser: 80-90% accuracy (depends on profile visibility)

### Duplicate Prevention
The scraper automatically checks existing sheet data and skips duplicate profile URLs.

## Troubleshooting

### "PROXYCURL_API_KEY not found"
- Make sure you added the API key to `.env`
- Restart your terminal/IDE after editing `.env`

### "GOOGLE_SHEET_ID not set"
- Add `LINKEDIN_SHEET_ID=your_sheet_id` to `.env`
- Get Sheet ID from the URL: `docs.google.com/spreadsheets/d/[SHEET_ID]/edit`

### "Login failed" (Browser Method)
- Check credentials in `.env`
- LinkedIn may require CAPTCHA - run with `headless=False`
- Try using a different IP/VPN
- Your account may be restricted (wait 24 hours)

### "No profiles found"
- Try broader search terms
- Remove filters one by one
- Check if your search terms are spelled correctly
- Try different location names (e.g., "US" vs "United States")

### "API request failed: 401"
- Your Proxycurl API key is invalid
- Key may have expired or credits exhausted
- Check your Proxycurl dashboard

### "API request failed: 429"
- Rate limit exceeded
- Wait 60 seconds and try again
- Reduce `max_results` or increase `RATE_LIMIT_DELAY`

## Compliance & Ethics

⚠️ **Important Legal Considerations:**

1. **LinkedIn Terms of Service**: Web scraping may violate LinkedIn's ToS
2. **Recommended Approach**: Use Proxycurl (licensed data provider)
3. **Data Privacy**: Only collect publicly available information
4. **GDPR Compliance**: If in EU, ensure data subject rights
5. **Purpose Limitation**: Only use data for stated purpose (sales, research, etc.)

### Ethical Guidelines
✅ Use data for legitimate business purposes
✅ Respect privacy and opt-out requests
✅ Secure and protect scraped data
✅ Delete data when no longer needed
❌ Don't spam or harass contacts
❌ Don't sell data to third parties without consent

## Scheduled Automation

### Using Modal (Webhook)
Create a webhook to run scraper automatically:

```bash
# Add webhook endpoint
python execution/add_webhook.py --name linkedin_daily_ceo_scrape --directive scrape_linkedin_profiles
```

### Using Cron (Linux/Mac)
```bash
# Edit crontab
crontab -e

# Add line to run daily at 9am
0 9 * * * cd /path/to/project && python execution/scrape_linkedin.py --designation "CEO" --max-results 50
```

### Using Task Scheduler (Windows)
1. Open Task Scheduler
2. Create Basic Task
3. Set trigger (daily, weekly, etc.)
4. Action: Start a program
5. Program: `python`
6. Arguments: `C:\path\to\project\execution\scrape_linkedin.py --designation "CEO"`

## Support

### Need Help?
- Check the directive: `directives/scrape_linkedin_profiles.md`
- Review logs and error messages
- Test with `--dry-run` first
- Start with small `--max-results` (5-10) for testing

### API Documentation
- [Proxycurl Docs](https://nubela.co/proxycurl/docs)
- [Google Sheets API](https://developers.google.com/sheets/api)
- [Playwright Docs](https://playwright.dev/python/)

## Example Workflows

### Lead Generation for Sales
```bash
# Find decision makers at tech startups
python execution/scrape_linkedin.py \
  --designation "Head of Sales" \
  --industry "Technology" \
  --keywords "B2B SaaS, startup" \
  --max-results 100
```

### Recruiting Pipeline
```bash
# Find engineers with specific skills
python execution/scrape_linkedin.py \
  --designation "Software Engineer" \
  --location "Remote" \
  --keywords "Python, AWS, React" \
  --max-results 200
```

### Market Research
```bash
# Analyze competitor leadership
python execution/scrape_linkedin.py \
  --keywords "competitor_name_here" \
  --designation "executive" \
  --max-results 50
```

### Investor Relations
```bash
# Find VCs in specific sectors
python execution/scrape_linkedin.py \
  --designation "Partner" \
  --industry "Venture Capital" \
  --keywords "fintech, seed stage" \
  --max-results 75
```

---

**Questions?** Open an issue or update the directive with your learnings!
