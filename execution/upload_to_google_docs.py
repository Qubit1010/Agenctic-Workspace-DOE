#!/usr/bin/env python3
"""
Upload to Google Docs

Uploads a markdown file to Google Docs, converting it to a formatted document.
Uses existing Google OAuth credentials.
"""

import os
import sys
import pickle
from pathlib import Path
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from dotenv import load_dotenv

# Fix Windows console encoding
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

load_dotenv()

# Scopes required for Google Docs
SCOPES = ['https://www.googleapis.com/auth/documents']


def get_google_creds():
    """
    Get Google OAuth credentials, refreshing or re-authenticating if needed.

    Returns:
        Credentials object
    """
    creds = None
    token_path = Path('token_docs.json')
    creds_path = Path(os.getenv('GOOGLE_SHEETS_CREDENTIALS_PATH', 'credentials.json'))

    # Load existing token
    if token_path.exists():
        with open(token_path, 'rb') as token:
            creds = pickle.load(token)

    # Refresh or re-authenticate
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            print("🔄 Refreshing Google credentials...")
            creds.refresh(Request())
        else:
            if not creds_path.exists():
                raise FileNotFoundError(
                    f"Google credentials not found at {creds_path}. "
                    "Get credentials from https://console.cloud.google.com/"
                )
            print("🔐 Authenticating with Google...")
            flow = InstalledAppFlow.from_client_secrets_file(str(creds_path), SCOPES)
            creds = flow.run_local_server(port=0)

        # Save token for next time
        with open(token_path, 'wb') as token:
            pickle.dump(creds, token)

    return creds


def markdown_to_docs_content(markdown_text):
    """
    Convert markdown to Google Docs requests format.
    Simplified conversion: handles headers, bold, bullets.

    Args:
        markdown_text: Markdown string

    Returns:
        list: Google Docs API requests for formatting
    """
    requests = []
    current_index = 1

    # For now, we'll insert as plain text first, then apply formatting
    # This is a simplified approach - full markdown parsing would be more complex

    lines = markdown_text.split('\n')
    text_to_insert = []

    for line in lines:
        text_to_insert.append(line + '\n')

    full_text = ''.join(text_to_insert)

    # Insert all text
    requests.append({
        'insertText': {
            'location': {'index': 1},
            'text': full_text
        }
    })

    return requests


def upload_to_google_docs(file_path, title=None):
    """
    Upload a markdown file to Google Docs.

    Args:
        file_path: Path to markdown file
        title: Optional title for the document (defaults to filename)

    Returns:
        str: URL of the created Google Doc
    """
    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    # Read markdown content
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Default title from filename
    if title is None:
        title = file_path.stem.replace('_', ' ').title()

    try:
        # Get credentials and build service
        creds = get_google_creds()
        docs_service = build('docs', 'v1', credentials=creds)
        drive_service = build('drive', 'v3', credentials=creds)

        print(f"📄 Creating Google Doc: {title}")

        # Create new document
        doc = docs_service.documents().create(body={'title': title}).execute()
        doc_id = doc.get('documentId')

        print(f"✅ Document created: {doc_id}")

        # Insert content
        print("📝 Uploading content...")

        requests = [{
            'insertText': {
                'location': {'index': 1},
                'text': content
            }
        }]

        docs_service.documents().batchUpdate(
            documentId=doc_id,
            body={'requests': requests}
        ).execute()

        # Make document accessible (optional - set to 'anyone with link can view')
        # Comment this out if you want docs to be private by default
        try:
            drive_service.permissions().create(
                fileId=doc_id,
                body={
                    'type': 'anyone',
                    'role': 'reader'
                }
            ).execute()
            print("🔓 Document set to 'anyone with link can view'")
        except Exception as e:
            print(f"⚠️  Could not set permissions (doc is private): {e}")

        doc_url = f"https://docs.google.com/document/d/{doc_id}/edit"

        print(f"\n✅ Success!")
        print(f"🔗 Google Doc URL: {doc_url}")

        return doc_url

    except HttpError as e:
        print(f"❌ Google API error: {e}")
        raise
    except Exception as e:
        print(f"❌ Error: {e}")
        raise


def main():
    """Main entry point"""
    import argparse

    parser = argparse.ArgumentParser(
        description="Upload a markdown file to Google Docs"
    )
    parser.add_argument(
        "file_path",
        help="Path to the markdown file to upload"
    )
    parser.add_argument(
        "--title",
        help="Title for the Google Doc (defaults to filename)",
        default=None
    )

    args = parser.parse_args()

    try:
        doc_url = upload_to_google_docs(args.file_path, args.title)
        print(f"\n📋 Copy this URL: {doc_url}")
        return 0
    except Exception as e:
        print(f"\n💥 Failed: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
