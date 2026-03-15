"""
Upwork RSS Feed Tracker
Monitors Upwork RSS feeds, scores jobs, and outputs to Google Sheets
"""

import feedparser
import re
from datetime import datetime, timedelta
from bs4 import BeautifulSoup
from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials
import os
import sys
from dotenv import load_dotenv

# Fix Windows console encoding
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

# Load environment variables
load_dotenv()

# ============================================
# CONFIGURATION - Edit these values
# ============================================

RSS_FEEDS = [
    {"url": "https://www.upwork.com/ab/feed/jobs/rss?q=n8n&sort=recency", "term": "n8n"},
    {"url": "https://www.upwork.com/ab/feed/jobs/rss?q=AI%20Agent&sort=recency", "term": "AI Agent"},
    {"url": "https://www.upwork.com/ab/feed/jobs/rss?q=python%20script&sort=recency", "term": "Python script"},
]

LOOKBACK_HOURS = 168  # Only process jobs from the last 7 days (temporarily for testing)

HIGH_VALUE_KEYWORDS = [
    "urgent", "long term", "ongoing", "experienced",
    "immediate", "asap", "senior", "expert"
]

BUDGET_THRESHOLD = 100  # Fixed budget threshold
HOURLY_THRESHOLD = 20   # Hourly rate threshold

# Your Google Sheet ID (get from URL: docs.google.com/spreadsheets/d/{SHEET_ID}/edit)
GOOGLE_SHEET_ID = os.getenv("UPWORK_SHEET_ID", "REPLACE_WITH_YOUR_SHEET_ID")
SHEET_NAME = "Sheet1"  # Tab name in the sheet (default first sheet)

# ============================================
# END CONFIGURATION
# ============================================


def parse_job_description(html_content):
    """
    Parse the HTML description from Upwork RSS feed to extract structured data
    """
    soup = BeautifulSoup(html_content, 'html.parser')

    data = {
        "budget": None,
        "hourly_range": None,
        "payment_verified": False,
        "client_spending": None,
        "client_location": None,
        "skills": [],
        "description_text": ""
    }

    # Get full text
    text = soup.get_text()
    data["description_text"] = text

    # Payment verification
    if "payment verified" in text.lower() or "payment method verified" in text.lower():
        data["payment_verified"] = True

    # Budget patterns
    budget_match = re.search(r'\$(\d+(?:,\d{3})*(?:\.\d{2})?)', text)
    if budget_match:
        data["budget"] = budget_match.group(1)

    # Hourly range
    hourly_match = re.search(r'\$(\d+\.?\d*)\s*-\s*\$(\d+\.?\d*)', text)
    if hourly_match:
        data["hourly_range"] = f"${hourly_match.group(1)}-${hourly_match.group(2)}"

    # Client spending
    spending_match = re.search(r'\$(\d+(?:,\d{3})*)[kK]?\+?\s*(?:spent|total)', text, re.IGNORECASE)
    if spending_match:
        data["client_spending"] = spending_match.group(0)

    # Location
    location_match = re.search(r'Location:\s*([^\n]+)', text)
    if location_match:
        data["client_location"] = location_match.group(1).strip()

    return data


def calculate_star_rating(job_data, description_data):
    """
    Calculate star rating (1-5) based on job quality indicators
    """
    stars = 0
    description_lower = description_data["description_text"].lower()

    # +1 Star: Payment Verified
    if description_data["payment_verified"]:
        stars += 1

    # +1 Star: Client has spending history
    if description_data["client_spending"]:
        stars += 1

    # +1 Star: Budget above threshold
    budget_qualifies = False
    if description_data["budget"]:
        try:
            budget_value = float(description_data["budget"].replace(",", ""))
            if budget_value > BUDGET_THRESHOLD:
                budget_qualifies = True
        except:
            pass

    if description_data["hourly_range"]:
        try:
            hourly_min = float(description_data["hourly_range"].split("-")[0].replace("$", ""))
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
    negative_indicators = ["entry level", "unverified", "no payment method"]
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


def get_google_sheets_service():
    """Initialize Google Sheets API service"""
    from google.auth.transport.requests import Request
    from google_auth_oauthlib.flow import InstalledAppFlow
    import os.path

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
        rows.append([
            job["date_posted"],
            job["title"],
            job["link"],
            job["star_display"],
            job["budget_info"],
            job["category"],
            job["client_info"]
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


def fetch_and_process_feeds():
    """Main function to fetch RSS feeds and process jobs"""
    cutoff_time = datetime.now() - timedelta(hours=LOOKBACK_HOURS)
    all_jobs = []

    print(f"\n{'='*60}")
    print(f"Upwork RSS Feed Tracker")
    print(f"{'='*60}")
    print(f"Looking back: {LOOKBACK_HOURS} hours")
    print(f"Cutoff time: {cutoff_time.strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*60}\n")

    # Get Google Sheets service
    service = get_google_sheets_service()
    ensure_sheet_headers(service)
    existing_urls = get_existing_urls(service)

    print(f"Existing jobs in sheet: {len(existing_urls)}\n")

    # Process each RSS feed
    for feed_config in RSS_FEEDS:
        feed_url = feed_config["url"]
        search_term = feed_config["term"]

        print(f"Fetching: {search_term}")
        print(f"URL: {feed_url}")

        try:
            feed = feedparser.parse(feed_url)
            feed_jobs = []

            for entry in feed.entries:
                # Parse date
                published_date = datetime(*entry.published_parsed[:6])

                # Filter by date
                if published_date < cutoff_time:
                    continue

                # Skip duplicates
                job_url = entry.link
                if job_url in existing_urls:
                    continue

                # Parse description
                description_data = parse_job_description(entry.description)

                # Calculate star rating
                star_rating = calculate_star_rating(entry, description_data)

                # Build client info string
                client_info_parts = []
                if description_data["payment_verified"]:
                    client_info_parts.append("✓ Payment Verified")
                if description_data["client_spending"]:
                    client_info_parts.append(f"Spent: {description_data['client_spending']}")
                if description_data["client_location"]:
                    client_info_parts.append(description_data["client_location"])

                client_info = " | ".join(client_info_parts) if client_info_parts else "N/A"

                # Build budget info
                budget_info = description_data["hourly_range"] or description_data["budget"] or "Not specified"

                job = {
                    "date_posted": published_date.strftime('%Y-%m-%d %H:%M'),
                    "title": entry.title,
                    "link": job_url,
                    "star_rating": star_rating,
                    "star_display": stars_to_display(star_rating),
                    "budget_info": budget_info,
                    "category": search_term,
                    "client_info": client_info
                }

                feed_jobs.append(job)
                all_jobs.append(job)

            print(f"  → Found {len(feed_jobs)} new jobs (★{sum(j['star_rating'] for j in feed_jobs)/max(len(feed_jobs),1):.1f} avg)\n")

        except Exception as e:
            print(f"  ✗ Error fetching feed: {e}\n")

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
    fetch_and_process_feeds()
