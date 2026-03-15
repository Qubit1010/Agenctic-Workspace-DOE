"""
Upwork Web Scraper
Scrapes Upwork job listings, scores jobs, and outputs to Google Sheets
"""

import re
import sys
import time
from datetime import datetime, timedelta
from urllib.parse import quote
from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeout
from bs4 import BeautifulSoup
from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from google_auth_oauthlib.flow import InstalledAppFlow
import os
from dotenv import load_dotenv

# Fix Windows console encoding
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

# Load environment variables
load_dotenv()

# ============================================
# CONFIGURATION - Edit these values
# ============================================

SEARCH_TERMS = [
    "n8n",
    "AI Agent",
    "Python script",
]

LOOKBACK_HOURS = 24  # Only process jobs from the last 24 hours

HIGH_VALUE_KEYWORDS = [
    "urgent", "long term", "ongoing", "experienced",
    "immediate", "asap", "senior", "expert", "full-time"
]

BUDGET_THRESHOLD = 100  # Fixed budget threshold
HOURLY_THRESHOLD = 20   # Hourly rate threshold

# Your Google Sheet ID (get from URL: docs.google.com/spreadsheets/d/{SHEET_ID}/edit)
GOOGLE_SHEET_ID = os.getenv("UPWORK_SHEET_ID", "REPLACE_WITH_YOUR_SHEET_ID")
SHEET_NAME = "Sheet1"  # Tab name in the sheet (default first sheet)

# Scraping settings
HEADLESS = True  # Set to False to see browser window (useful for debugging)
MAX_JOBS_PER_SEARCH = 50  # Maximum number of jobs to process per search term

# ============================================
# END CONFIGURATION
# ============================================


def parse_relative_time(time_str):
    """
    Parse relative time strings like 'Posted 2 hours ago' or 'Posted just now'
    Returns datetime object
    """
    time_str = time_str.lower().strip()
    now = datetime.now()

    if "just now" in time_str or "moment ago" in time_str:
        return now

    # Extract number and unit
    match = re.search(r'(\d+)\s*(minute|hour|day|week|month)', time_str)
    if not match:
        return None

    amount = int(match.group(1))
    unit = match.group(2)

    if "minute" in unit:
        return now - timedelta(minutes=amount)
    elif "hour" in unit:
        return now - timedelta(hours=amount)
    elif "day" in unit:
        return now - timedelta(days=amount)
    elif "week" in unit:
        return now - timedelta(weeks=amount)
    elif "month" in unit:
        return now - timedelta(days=amount * 30)

    return None


def extract_budget_info(job_card):
    """Extract budget or hourly rate from job card"""
    budget_text = ""
    try:
        # Look for budget/hourly rate in various possible locations
        budget_elem = job_card.select_one('[data-test="job-type-label"]')
        if budget_elem:
            budget_text = budget_elem.get_text(strip=True)

        # Also check for price elements
        price_elems = job_card.select('[data-test*="price"], [data-test*="budget"], [data-test*="hourly"]')
        for elem in price_elems:
            budget_text += " " + elem.get_text(strip=True)

    except Exception as e:
        pass

    return budget_text.strip() if budget_text else "Not specified"


def extract_client_info(job_card):
    """Extract client payment verification and spending history"""
    client_info = {
        "payment_verified": False,
        "client_spending": None,
        "location": None,
        "rating": None
    }

    try:
        # Get all text from the card
        card_text = job_card.get_text()

        # Check for payment verified
        if "payment verified" in card_text.lower() or "payment method verified" in card_text.lower():
            client_info["payment_verified"] = True

        # Look for spending patterns
        spending_match = re.search(r'\$(\d+(?:,\d{3})*)[kK]?\+?\s*(?:spent|total)', card_text, re.IGNORECASE)
        if spending_match:
            client_info["client_spending"] = spending_match.group(0)

        # Look for location
        location_elems = job_card.select('[data-test*="location"]')
        if location_elems:
            client_info["location"] = location_elems[0].get_text(strip=True)

        # Look for rating
        rating_match = re.search(r'(\d+(?:\.\d+)?)\s*(?:stars?|rating)', card_text, re.IGNORECASE)
        if rating_match:
            client_info["rating"] = rating_match.group(1)

    except Exception as e:
        pass

    return client_info


def calculate_star_rating(job_data):
    """
    Calculate star rating (1-5) based on job quality indicators
    """
    stars = 0
    description_lower = job_data.get("description", "").lower()
    budget_lower = job_data.get("budget_info", "").lower()

    # +1 Star: Payment Verified
    if job_data.get("payment_verified", False):
        stars += 1

    # +1 Star: Client has spending history
    if job_data.get("client_spending"):
        stars += 1

    # +1 Star: Budget above threshold
    budget_qualifies = False

    # Check fixed budget
    budget_match = re.search(r'\$(\d+(?:,\d{3})*)', budget_lower)
    if budget_match:
        try:
            budget_value = float(budget_match.group(1).replace(",", ""))
            if budget_value > BUDGET_THRESHOLD:
                budget_qualifies = True
        except:
            pass

    # Check hourly rate
    hourly_match = re.search(r'\$(\d+(?:\.\d+)?)\s*(?:-|to|–)\s*\$(\d+(?:\.\d+)?)', budget_lower)
    if hourly_match:
        try:
            hourly_min = float(hourly_match.group(1))
            if hourly_min > HOURLY_THRESHOLD:
                budget_qualifies = True
        except:
            pass

    if budget_qualifies:
        stars += 1

    # +1 Star: Contains high-value keywords
    has_high_value = any(keyword.lower() in description_lower for keyword in HIGH_VALUE_KEYWORDS)
    if has_high_value:
        stars += 1

    # -1 Star: Contains negative indicators
    negative_indicators = ["entry level", "beginner", "unverified", "no payment method"]
    has_negative = any(indicator in description_lower for indicator in negative_indicators)
    if has_negative:
        stars -= 1

    # Ensure stars are between 1 and 5
    stars = max(1, min(5, stars))

    return stars


def stars_to_display(rating):
    """Convert numeric rating to star symbols"""
    full_stars = "★" * rating
    empty_stars = "☆" * (5 - rating)
    return full_stars + empty_stars


def scrape_upwork_jobs(search_term, page):
    """
    Scrape Upwork jobs for a given search term
    Returns list of job dictionaries
    """
    jobs = []
    encoded_term = quote(search_term)
    url = f"https://www.upwork.com/nx/search/jobs/?q={encoded_term}&sort=recency"

    print(f"  Navigating to: {url}")

    try:
        page.goto(url, wait_until="domcontentloaded", timeout=60000)

        # Wait for Cloudflare challenge to complete
        print(f"  → Waiting for Cloudflare verification...")
        time.sleep(15)  # Give Cloudflare time to verify

        # Check if we passed Cloudflare
        if "challenge" in page.content().lower() or "cloudflare" in page.url.lower():
            print(f"  ⚠ Cloudflare challenge detected, waiting longer...")
            time.sleep(15)  # Additional wait

        # Save screenshot for debugging
        page.screenshot(path=f".tmp/upwork_{search_term.replace(' ', '_')}.png")
        print(f"  → Screenshot saved to .tmp/upwork_{search_term.replace(' ', '_')}.png")

        # Get page content
        content = page.content()
        soup = BeautifulSoup(content, 'html.parser')

        # Find job cards (Upwork uses various selectors, we'll try multiple)
        job_cards = soup.select('[data-test="job-tile"], article[class*="job"], section[class*="job"]')

        if not job_cards:
            print(f"  ⚠ No job cards found. Trying alternative selectors...")
            # Try finding any article or section that might be a job card
            job_cards = soup.select('article, section[class*="UpCLineClamp"]')

        print(f"  Found {len(job_cards)} potential job cards")

        cutoff_time = datetime.now() - timedelta(hours=LOOKBACK_HOURS)

        for idx, card in enumerate(job_cards[:MAX_JOBS_PER_SEARCH]):
            try:
                # Extract title and link
                title_elem = card.select_one('h2 a, h3 a, a[class*="JobTitle"], [data-test="job-title"] a')
                if not title_elem:
                    continue

                title = title_elem.get_text(strip=True)
                link = title_elem.get('href', '')

                # Make full URL
                if link.startswith('/'):
                    link = f"https://www.upwork.com{link}"

                # Extract posted time
                time_elem = card.select_one('[data-test*="posted"], [class*="posted"]')
                posted_time_str = time_elem.get_text(strip=True) if time_elem else "Unknown"

                # Parse relative time
                posted_time = parse_relative_time(posted_time_str)
                if not posted_time:
                    posted_time = datetime.now()  # Default to now if can't parse

                # Filter by time
                if posted_time < cutoff_time:
                    continue

                # Extract description
                desc_elem = card.select_one('[data-test="job-description"], p[class*="description"]')
                description = desc_elem.get_text(strip=True) if desc_elem else ""

                # Extract budget info
                budget_info = extract_budget_info(card)

                # Extract client info
                client_info = extract_client_info(card)

                # Build job data
                job_data = {
                    "title": title,
                    "link": link,
                    "posted_time": posted_time,
                    "description": description,
                    "budget_info": budget_info,
                    "payment_verified": client_info["payment_verified"],
                    "client_spending": client_info["client_spending"],
                    "location": client_info["location"],
                    "category": search_term
                }

                # Calculate star rating
                job_data["star_rating"] = calculate_star_rating(job_data)

                jobs.append(job_data)

            except Exception as e:
                print(f"  ⚠ Error parsing job card {idx}: {e}")
                continue

    except PlaywrightTimeout:
        print(f"  ✗ Timeout loading page")
        try:
            # Save screenshot for debugging
            page.screenshot(path=f".tmp/upwork_timeout_{search_term.replace(' ', '_')}.png")
            print(f"  → Screenshot saved to .tmp/upwork_timeout_{search_term.replace(' ', '_')}.png")
        except:
            pass
    except Exception as e:
        print(f"  ✗ Error scraping: {e}")

    return jobs


def get_google_sheets_service():
    """Initialize Google Sheets API service"""
    SCOPES = ['https://www.googleapis.com/auth/spreadsheets']
    creds = None

    # The file token.json stores the user's access and refresh tokens
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)

    # If there are no (valid) credentials available, let the user log in
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file('credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)

        # Save the credentials for the next run
        with open('token.json', 'w') as token:
            token.write(creds.to_json())

    service = build('sheets', 'v4', credentials=creds)
    return service


def get_existing_urls(service):
    """Fetch existing job URLs from the sheet to prevent duplicates"""
    try:
        result = service.spreadsheets().values().get(
            spreadsheetId=GOOGLE_SHEET_ID,
            range=f"{SHEET_NAME}!C:C"  # Column C contains URLs
        ).execute()

        values = result.get('values', [])
        # Skip header row and extract URLs
        return set(row[0] for row in values[1:] if row)
    except Exception as e:
        print(f"Note: Could not fetch existing URLs (sheet might be empty): {e}")
        return set()


def ensure_sheet_headers(service):
    """Ensure the sheet has proper headers"""
    headers = [
        "Date Posted",
        "Job Title",
        "Link",
        "Star Rating",
        "Budget/Hourly",
        "Category",
        "Client Info"
    ]

    try:
        # Check if headers exist
        result = service.spreadsheets().values().get(
            spreadsheetId=GOOGLE_SHEET_ID,
            range=f"{SHEET_NAME}!A1:G1"
        ).execute()

        existing = result.get('values', [])
        if not existing or existing[0] != headers:
            # Write headers
            service.spreadsheets().values().update(
                spreadsheetId=GOOGLE_SHEET_ID,
                range=f"{SHEET_NAME}!A1:G1",
                valueInputOption="RAW",
                body={"values": [headers]}
            ).execute()
            print("✓ Sheet headers created")
    except Exception as e:
        print(f"Error ensuring headers: {e}")


def append_jobs_to_sheet(service, jobs):
    """Append new jobs to Google Sheet"""
    if not jobs:
        print("No new jobs to append")
        return

    rows = []
    for job in jobs:
        # Build client info string
        client_info_parts = []
        if job.get("payment_verified"):
            client_info_parts.append("✓ Payment Verified")
        if job.get("client_spending"):
            client_info_parts.append(f"Spent: {job['client_spending']}")
        if job.get("location"):
            client_info_parts.append(job["location"])

        client_info = " | ".join(client_info_parts) if client_info_parts else "N/A"

        rows.append([
            job["posted_time"].strftime('%Y-%m-%d %H:%M'),
            job["title"],
            job["link"],
            stars_to_display(job["star_rating"]),
            job["budget_info"],
            job["category"],
            client_info
        ])

    try:
        service.spreadsheets().values().append(
            spreadsheetId=GOOGLE_SHEET_ID,
            range=f"{SHEET_NAME}!A:G",
            valueInputOption="USER_ENTERED",  # This makes URLs clickable
            body={"values": rows}
        ).execute()

        print(f"✓ Appended {len(jobs)} new jobs to sheet")
    except Exception as e:
        print(f"Error appending to sheet: {e}")


def main():
    """Main function to scrape Upwork and process jobs"""
    print(f"\n{'='*60}")
    print(f"Upwork Web Scraper")
    print(f"{'='*60}")
    print(f"Looking back: {LOOKBACK_HOURS} hours")
    print(f"Cutoff time: {(datetime.now() - timedelta(hours=LOOKBACK_HOURS)).strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*60}\n")

    # Get Google Sheets service
    service = get_google_sheets_service()
    ensure_sheet_headers(service)
    existing_urls = get_existing_urls(service)

    print(f"Existing jobs in sheet: {len(existing_urls)}\n")

    all_jobs = []

    # Launch browser
    with sync_playwright() as p:
        print("Launching browser...")
        browser = p.chromium.launch(
            headless=HEADLESS,
            args=[
                '--disable-blink-features=AutomationControlled',
                '--disable-dev-shm-usage',
                '--no-sandbox'
            ]
        )
        context = browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            viewport={'width': 1920, 'height': 1080},
            locale='en-US',
            timezone_id='America/New_York'
        )

        # Add stealth scripts
        page = context.new_page()
        page.add_init_script("""
            Object.defineProperty(navigator, 'webdriver', {
                get: () => undefined
            });
        """)

        # Process each search term
        for search_term in SEARCH_TERMS:
            print(f"\n{'─'*60}")
            print(f"Searching: {search_term}")
            print(f"{'─'*60}")

            jobs = scrape_upwork_jobs(search_term, page)

            # Filter out duplicates
            new_jobs = [job for job in jobs if job["link"] not in existing_urls]

            if new_jobs:
                avg_rating = sum(j['star_rating'] for j in new_jobs) / len(new_jobs)
                print(f"  → Found {len(new_jobs)} new jobs (★{avg_rating:.1f} avg)")
                all_jobs.extend(new_jobs)
            else:
                print(f"  → No new jobs found")

            time.sleep(2)  # Delay between searches

        browser.close()

    # Append to Google Sheet
    if all_jobs:
        print(f"\n{'='*60}")
        print(f"Total new jobs found: {len(all_jobs)}")
        print(f"Appending to Google Sheet...")
        print(f"{'='*60}\n")

        append_jobs_to_sheet(service, all_jobs)

        # Show summary
        print("\nSummary by star rating:")
        for stars in range(5, 0, -1):
            count = sum(1 for job in all_jobs if job['star_rating'] == stars)
            if count > 0:
                print(f"  {stars_to_display(stars)}: {count} jobs")
    else:
        print("\n✓ No new jobs found")

    print(f"\n{'='*60}")
    print("Done!")
    print(f"{'='*60}\n")


if __name__ == "__main__":
    main()
