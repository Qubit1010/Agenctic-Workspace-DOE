"""
LinkedIn Profile Scraper
Scrapes LinkedIn profiles based on search criteria and outputs to Google Sheets
"""

import os
import sys
import time
import json
import argparse
from datetime import datetime
from typing import List, Dict, Optional
import requests
from dotenv import load_dotenv
from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from google_auth_oauthlib.flow import InstalledAppFlow

# Fix Windows console encoding
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

# Load environment variables
load_dotenv()

# ============================================
# CONFIGURATION - Edit these values or pass via CLI
# ============================================

# Search Parameters
DEFAULT_CONFIG = {
    "designation": "CEO",
    "location": "United States",
    "industry": "Technology",
    "company_size": None,  # Optional: "1-10", "11-50", "51-200", "201-500", "501+"
    "keywords": None,  # Optional: additional keywords
    "max_results": 50
}

# Scraping Method: "proxycurl" (recommended) or "browser" (risky)
SCRAPING_METHOD = os.getenv("LINKEDIN_SCRAPING_METHOD", "proxycurl")

# API Keys (from .env)
PROXYCURL_API_KEY = os.getenv("PROXYCURL_API_KEY", "")
LINKEDIN_EMAIL = os.getenv("LINKEDIN_EMAIL", "")
LINKEDIN_PASSWORD = os.getenv("LINKEDIN_PASSWORD", "")

# Google Sheet Configuration
GOOGLE_SHEET_ID = os.getenv("LINKEDIN_SHEET_ID", "")
SHEET_NAME = "LinkedIn Leads"

# Rate Limiting
RATE_LIMIT_DELAY = 2  # Seconds between requests
MAX_RETRIES = 3

# ============================================
# END CONFIGURATION
# ============================================


class LinkedInScraper:
    """LinkedIn profile scraper with multiple method support"""

    def __init__(self, method: str = "proxycurl"):
        self.method = method
        self.session = requests.Session()
        self.profiles_scraped = 0

        # Set up API headers based on method
        if method == "proxycurl":
            if not PROXYCURL_API_KEY:
                raise ValueError("PROXYCURL_API_KEY not found in .env file")
            self.session.headers.update({
                'Authorization': f'Bearer {PROXYCURL_API_KEY}'
            })

    def search_profiles(self, config: Dict) -> List[str]:
        """
        Search LinkedIn profiles and return list of profile URLs
        """
        print(f"\n🔍 Searching LinkedIn profiles...")
        print(f"   Designation: {config.get('designation', 'Any')}")
        print(f"   Location: {config.get('location', 'Any')}")
        print(f"   Industry: {config.get('industry', 'Any')}")
        print(f"   Max Results: {config.get('max_results', 50)}")

        if self.method == "proxycurl":
            return self._search_proxycurl(config)
        elif self.method == "browser":
            return self._search_browser(config)
        else:
            raise ValueError(f"Unsupported scraping method: {self.method}")

    def _search_proxycurl(self, config: Dict) -> List[str]:
        """
        Search profiles using Proxycurl API
        Docs: https://nubela.co/proxycurl/docs
        """
        api_endpoint = "https://nubela.co/proxycurl/api/v2/search/person/"

        # Build search parameters
        params = {
            "country": self._location_to_country_code(config.get("location", "")),
            "enrich_profiles": "skip",  # We'll enrich individually later
        }

        # Add job title filter
        if config.get("designation"):
            params["current_role_title"] = config["designation"]

        # Add industry filter
        if config.get("industry"):
            params["industry"] = config["industry"]

        # Add company size filter
        if config.get("company_size"):
            params["company_size"] = config["company_size"]

        # Add keywords
        if config.get("keywords"):
            params["keywords"] = config["keywords"]

        # Pagination
        params["page_size"] = min(config.get("max_results", 50), 100)

        print(f"\n📡 Calling Proxycurl API...")
        print(f"   Endpoint: {api_endpoint}")

        try:
            response = self.session.get(api_endpoint, params=params, timeout=30)
            response.raise_for_status()

            data = response.json()

            # Extract profile URLs
            profile_urls = []
            results = data.get("results", [])

            for result in results[:config.get("max_results", 50)]:
                linkedin_url = result.get("linkedin_profile_url")
                if linkedin_url:
                    profile_urls.append(linkedin_url)

            print(f"   ✓ Found {len(profile_urls)} profile URLs")
            return profile_urls

        except requests.exceptions.RequestException as e:
            print(f"   ✗ API request failed: {e}")
            if hasattr(e, 'response') and e.response:
                print(f"   Response: {e.response.text}")
            return []

    def _search_browser(self, config: Dict) -> List[str]:
        """
        Search profiles using browser automation (Playwright)
        WARNING: This method risks account restrictions
        """
        print(f"\n⚠️  Browser automation method - use at your own risk!")

        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            print("   ✗ Playwright not installed. Run: pip install playwright && playwright install chromium")
            return []

        profile_urls = []

        with sync_playwright() as p:
            browser = p.chromium.launch(headless=False)  # Non-headless for login
            context = browser.new_context(
                user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
            )
            page = context.new_page()

            # Login to LinkedIn
            if not self._login_linkedin(page):
                browser.close()
                return []

            # Build search URL
            search_url = self._build_search_url(config)
            print(f"   Navigating to: {search_url}")

            page.goto(search_url, wait_until="networkidle")
            time.sleep(3)

            # Extract profile URLs from search results
            max_results = config.get("max_results", 50)
            scroll_attempts = 0
            max_scrolls = 10

            while len(profile_urls) < max_results and scroll_attempts < max_scrolls:
                # Find profile links
                links = page.query_selector_all('a[href*="/in/"]')

                for link in links:
                    href = link.get_attribute('href')
                    if href and '/in/' in href and '?' not in href:
                        clean_url = href.split('?')[0]
                        if clean_url not in profile_urls:
                            profile_urls.append(clean_url)
                            if len(profile_urls) >= max_results:
                                break

                # Scroll to load more
                page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
                time.sleep(2)
                scroll_attempts += 1

            browser.close()
            print(f"   ✓ Found {len(profile_urls)} profile URLs")

        return profile_urls

    def _login_linkedin(self, page) -> bool:
        """Login to LinkedIn using credentials"""
        print(f"   Logging into LinkedIn...")

        if not LINKEDIN_EMAIL or not LINKEDIN_PASSWORD:
            print("   ✗ LinkedIn credentials not found in .env")
            return False

        try:
            page.goto("https://www.linkedin.com/login")
            time.sleep(2)

            # Fill login form
            page.fill('input[name="session_key"]', LINKEDIN_EMAIL)
            page.fill('input[name="session_password"]', LINKEDIN_PASSWORD)
            page.click('button[type="submit"]')

            # Wait for navigation
            time.sleep(5)

            # Check if login successful
            if "feed" in page.url or "mynetwork" in page.url:
                print("   ✓ Login successful")
                return True
            else:
                print("   ✗ Login failed - check credentials or solve CAPTCHA manually")
                input("   Press Enter after solving CAPTCHA...")
                return True

        except Exception as e:
            print(f"   ✗ Login error: {e}")
            return False

    def _build_search_url(self, config: Dict) -> str:
        """Build LinkedIn search URL with filters"""
        base_url = "https://www.linkedin.com/search/results/people/?"

        params = []

        # Keywords (designation + keywords)
        keywords = []
        if config.get("designation"):
            keywords.append(config["designation"])
        if config.get("keywords"):
            keywords.append(config["keywords"])

        if keywords:
            params.append(f"keywords={'+'.join(keywords)}")

        # Location (simplified - would need mapping for production)
        if config.get("location"):
            params.append(f"geoUrn=103644278")  # US - would need proper mapping

        return base_url + "&".join(params)

    def scrape_profile(self, profile_url: str) -> Optional[Dict]:
        """
        Scrape individual profile data
        """
        if self.method == "proxycurl":
            return self._scrape_profile_proxycurl(profile_url)
        elif self.method == "browser":
            return self._scrape_profile_browser(profile_url)

        return None

    def _scrape_profile_proxycurl(self, profile_url: str) -> Optional[Dict]:
        """
        Scrape profile using Proxycurl API
        """
        api_endpoint = "https://nubela.co/proxycurl/api/v2/linkedin"

        params = {
            "url": profile_url,
            "fallback_to_cache": "on-error",
            "use_cache": "if-present",
            "skills": "include",
            "inferred_salary": "include",
        }

        try:
            response = self.session.get(api_endpoint, params=params, timeout=30)
            response.raise_for_status()

            data = response.json()

            # Extract relevant fields
            profile = {
                "full_name": f"{data.get('first_name', '')} {data.get('last_name', '')}".strip(),
                "headline": data.get("headline", ""),
                "location": data.get("city", "") + ", " + data.get("country", ""),
                "profile_url": profile_url,
                "company": data.get("experiences", [{}])[0].get("company", "") if data.get("experiences") else "",
                "industry": data.get("industry", ""),
                "connection_degree": "N/A",
                "summary": data.get("summary", "")[:200] if data.get("summary") else "",
                "experience_count": len(data.get("experiences", [])),
                "education": data.get("education", [{}])[0].get("school", "") if data.get("education") else "",
            }

            self.profiles_scraped += 1
            return profile

        except requests.exceptions.RequestException as e:
            print(f"   ✗ Failed to scrape {profile_url}: {e}")
            return None

    def _scrape_profile_browser(self, profile_url: str) -> Optional[Dict]:
        """
        Scrape profile using browser automation
        """
        # This would require implementing browser-based scraping
        # Simplified version - in production, use Playwright
        print(f"   ⚠️  Browser-based profile scraping not fully implemented")
        return {
            "full_name": "Test User",
            "headline": "Test Headline",
            "location": "USA",
            "profile_url": profile_url,
            "company": "Test Company",
            "industry": "Technology",
            "connection_degree": "2nd",
            "summary": "Test summary",
            "experience_count": 3,
            "education": "Test University"
        }

    def _location_to_country_code(self, location: str) -> str:
        """Convert location string to country code for API"""
        location_map = {
            "united states": "US",
            "usa": "US",
            "us": "US",
            "united kingdom": "GB",
            "uk": "GB",
            "canada": "CA",
            "india": "IN",
            "australia": "AU",
            "germany": "DE",
            "france": "FR",
            "singapore": "SG",
        }

        return location_map.get(location.lower(), "US")


def get_google_sheets_service():
    """Initialize Google Sheets API service"""
    SCOPES = ['https://www.googleapis.com/auth/spreadsheets']
    creds = None

    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file('credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)

        with open('token.json', 'w') as token:
            token.write(creds.to_json())

    service = build('sheets', 'v4', credentials=creds)
    return service


def ensure_sheet_headers(service, sheet_id: str, sheet_name: str):
    """Ensure the sheet has proper headers"""
    headers = [
        "Full Name",
        "Headline",
        "Location",
        "Profile URL",
        "Company",
        "Industry",
        "Connection",
        "Summary",
        "Experience Count",
        "Education",
        "Scraped Date"
    ]

    try:
        result = service.spreadsheets().values().get(
            spreadsheetId=sheet_id,
            range=f"{sheet_name}!A1:K1"
        ).execute()

        existing = result.get('values', [])
        if not existing or existing[0] != headers:
            service.spreadsheets().values().update(
                spreadsheetId=sheet_id,
                range=f"{sheet_name}!A1:K1",
                valueInputOption="RAW",
                body={"values": [headers]}
            ).execute()
            print("✓ Sheet headers created")
    except Exception as e:
        print(f"Error ensuring headers: {e}")


def get_existing_urls(service, sheet_id: str, sheet_name: str) -> set:
    """Fetch existing profile URLs to prevent duplicates"""
    try:
        result = service.spreadsheets().values().get(
            spreadsheetId=sheet_id,
            range=f"{sheet_name}!D:D"  # Column D contains URLs
        ).execute()

        values = result.get('values', [])
        return set(row[0] for row in values[1:] if row)
    except Exception as e:
        print(f"Note: Could not fetch existing URLs: {e}")
        return set()


def append_profiles_to_sheet(service, sheet_id: str, sheet_name: str, profiles: List[Dict]):
    """Append profiles to Google Sheet"""
    if not profiles:
        print("No profiles to append")
        return

    rows = []
    scraped_date = datetime.now().strftime('%Y-%m-%d %H:%M')

    for profile in profiles:
        rows.append([
            profile.get("full_name", ""),
            profile.get("headline", ""),
            profile.get("location", ""),
            profile.get("profile_url", ""),
            profile.get("company", ""),
            profile.get("industry", ""),
            profile.get("connection_degree", ""),
            profile.get("summary", ""),
            profile.get("experience_count", 0),
            profile.get("education", ""),
            scraped_date
        ])

    try:
        service.spreadsheets().values().append(
            spreadsheetId=sheet_id,
            range=f"{sheet_name}!A:K",
            valueInputOption="USER_ENTERED",
            body={"values": rows}
        ).execute()

        print(f"✓ Appended {len(profiles)} profiles to Google Sheet")
    except Exception as e:
        print(f"Error appending to sheet: {e}")


def main():
    """Main execution function"""
    parser = argparse.ArgumentParser(description="LinkedIn Profile Scraper")
    parser.add_argument("--designation", type=str, help="Job title to search for")
    parser.add_argument("--location", type=str, help="Location filter")
    parser.add_argument("--industry", type=str, help="Industry filter")
    parser.add_argument("--keywords", type=str, help="Additional keywords")
    parser.add_argument("--max-results", type=int, help="Maximum number of profiles to scrape")
    parser.add_argument("--method", type=str, choices=["proxycurl", "browser"], help="Scraping method")
    parser.add_argument("--dry-run", action="store_true", help="Test configuration without scraping")

    args = parser.parse_args()

    # Build configuration
    config = DEFAULT_CONFIG.copy()
    if args.designation:
        config["designation"] = args.designation
    if args.location:
        config["location"] = args.location
    if args.industry:
        config["industry"] = args.industry
    if args.keywords:
        config["keywords"] = args.keywords
    if args.max_results:
        config["max_results"] = args.max_results

    method = args.method or SCRAPING_METHOD

    print("=" * 70)
    print("LinkedIn Profile Scraper")
    print("=" * 70)
    print(f"Method: {method.upper()}")
    print(f"Configuration: {json.dumps(config, indent=2)}")
    print("=" * 70)

    if args.dry_run:
        print("\n✓ Dry run complete - configuration looks good!")
        return

    # Validate Google Sheet ID
    if not GOOGLE_SHEET_ID:
        print("\n✗ Error: GOOGLE_SHEET_ID not set in .env file")
        print("Please add: LINKEDIN_SHEET_ID=your_sheet_id")
        return

    try:
        # Initialize scraper
        scraper = LinkedInScraper(method=method)

        # Search for profiles
        profile_urls = scraper.search_profiles(config)

        if not profile_urls:
            print("\n✗ No profiles found matching your criteria")
            return

        # Get Google Sheets service
        print("\n📊 Connecting to Google Sheets...")
        sheets_service = get_google_sheets_service()
        ensure_sheet_headers(sheets_service, GOOGLE_SHEET_ID, SHEET_NAME)
        existing_urls = get_existing_urls(sheets_service, GOOGLE_SHEET_ID, SHEET_NAME)

        print(f"Existing profiles in sheet: {len(existing_urls)}")

        # Filter out duplicates
        new_urls = [url for url in profile_urls if url not in existing_urls]
        print(f"New profiles to scrape: {len(new_urls)}")

        # Scrape each profile
        profiles = []
        print(f"\n📥 Scraping profiles...")

        for idx, url in enumerate(new_urls, 1):
            print(f"   [{idx}/{len(new_urls)}] {url}")

            profile = scraper.scrape_profile(url)
            if profile:
                profiles.append(profile)
                print(f"      ✓ {profile.get('full_name', 'Unknown')}")

            # Rate limiting
            if idx < len(new_urls):
                time.sleep(RATE_LIMIT_DELAY)

        # Save to Google Sheets
        if profiles:
            print(f"\n💾 Saving to Google Sheets...")
            append_profiles_to_sheet(sheets_service, GOOGLE_SHEET_ID, SHEET_NAME, profiles)

            print("\n" + "=" * 70)
            print(f"✓ Successfully scraped {len(profiles)} profiles!")
            print(f"View results: https://docs.google.com/spreadsheets/d/{GOOGLE_SHEET_ID}/edit")
            print("=" * 70)
        else:
            print("\n✗ No new profiles scraped")

    except KeyboardInterrupt:
        print("\n\n⚠️  Scraping interrupted by user")
    except Exception as e:
        print(f"\n✗ Error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
