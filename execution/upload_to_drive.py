#!/usr/bin/env python3
"""
Upload to Google Drive as Google Doc

Converts markdown to properly formatted Google Docs with headings, bold, links.
Uses Drive API and Docs API for formatting.
"""

import os
import sys
import re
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

# Scopes required for Google Drive and Docs
SCOPES = [
    'https://www.googleapis.com/auth/drive.file',
    'https://www.googleapis.com/auth/documents'
]


def get_google_creds():
    """
    Get Google OAuth credentials, refreshing or re-authenticating if needed.

    Returns:
        Credentials object
    """
    creds = None
    token_path = Path('token_drive_docs.json')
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


def parse_markdown_to_docs_requests(markdown_text):
    """
    Parse markdown and create Google Docs API requests for formatting.

    Handles:
    - Headings (# ## ###)
    - Bold (**text**)
    - Links ([text](url))
    - Preserves structure

    Returns:
        tuple: (plain_text, formatting_requests)
    """
    lines = markdown_text.split('\n')
    plain_text = []
    formatting_requests = []
    current_index = 1  # Google Docs uses 1-based indexing

    for line in lines:
        line_start_index = current_index

        # Check for headings
        heading_level = 0
        if line.startswith('# '):
            heading_level = 1
            line = line[2:]
        elif line.startswith('## '):
            heading_level = 2
            line = line[3:]
        elif line.startswith('### '):
            heading_level = 3
            line = line[4:]
        elif line.startswith('#### '):
            heading_level = 4
            line = line[5:]

        # Process inline formatting (bold and links)
        processed_line = ""
        i = 0
        while i < len(line):
            # Check for bold **text**
            if line[i:i+2] == '**':
                end = line.find('**', i+2)
                if end != -1:
                    bold_text = line[i+2:end]
                    processed_line += bold_text

                    # Add bold formatting request
                    bold_start = current_index + len(processed_line) - len(bold_text)
                    bold_end = current_index + len(processed_line)
                    formatting_requests.append({
                        'updateTextStyle': {
                            'range': {
                                'startIndex': bold_start,
                                'endIndex': bold_end
                            },
                            'textStyle': {
                                'bold': True
                            },
                            'fields': 'bold'
                        }
                    })

                    i = end + 2
                    continue

            # Check for links [text](url)
            if line[i] == '[':
                close_bracket = line.find(']', i)
                if close_bracket != -1 and close_bracket + 1 < len(line) and line[close_bracket + 1] == '(':
                    close_paren = line.find(')', close_bracket + 2)
                    if close_paren != -1:
                        link_text = line[i+1:close_bracket]
                        link_url = line[close_bracket+2:close_paren]
                        processed_line += link_text

                        # Add link formatting request
                        link_start = current_index + len(processed_line) - len(link_text)
                        link_end = current_index + len(processed_line)
                        formatting_requests.append({
                            'updateTextStyle': {
                                'range': {
                                    'startIndex': link_start,
                                    'endIndex': link_end
                                },
                                'textStyle': {
                                    'link': {
                                        'url': link_url
                                    },
                                    'fontSize': {
                                        'magnitude': 11,
                                        'unit': 'PT'
                                    }
                                },
                                'fields': 'link,fontSize'
                            }
                        })

                        i = close_paren + 1
                        continue

            processed_line += line[i]
            i += 1

        plain_text.append(processed_line)
        current_index += len(processed_line)

        # Add heading formatting if needed
        if heading_level > 0:
            line_end_index = current_index
            style_name = f'HEADING_{heading_level}'
            formatting_requests.append({
                'updateParagraphStyle': {
                    'range': {
                        'startIndex': line_start_index,
                        'endIndex': line_end_index
                    },
                    'paragraphStyle': {
                        'namedStyleType': style_name
                    },
                    'fields': 'namedStyleType'
                }
            })

        # Add newline
        plain_text.append('\n')
        current_index += 1

    return ''.join(plain_text), formatting_requests


def upload_to_drive(file_path, title=None, share=True):
    """
    Upload a file to Google Drive and convert to Google Docs format.

    Args:
        file_path: Path to file to upload
        title: Optional title for the document (defaults to filename)
        share: Whether to make the doc publicly viewable (default True)

    Returns:
        str: URL of the created Google Doc
    """
    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    # Default title from filename
    if title is None:
        title = file_path.stem.replace('_', ' ').title()

    # Read markdown content
    with open(file_path, 'r', encoding='utf-8') as f:
        markdown_content = f.read()

    try:
        # Get credentials and build services
        creds = get_google_creds()
        drive_service = build('drive', 'v3', credentials=creds)
        docs_service = build('docs', 'v1', credentials=creds)

        print(f"📄 Creating Google Doc: {title}")

        # Create empty document via Docs API
        doc = docs_service.documents().create(body={'title': title}).execute()
        file_id = doc.get('documentId')

        print(f"✅ Document created: {file_id}")
        print(f"📝 Converting markdown to formatted document...")

        # Parse markdown and get plain text + formatting requests
        plain_text, formatting_requests = parse_markdown_to_docs_requests(markdown_content)

        # Insert plain text first
        insert_request = {
            'insertText': {
                'location': {'index': 1},
                'text': plain_text
            }
        }

        docs_service.documents().batchUpdate(
            documentId=file_id,
            body={'requests': [insert_request]}
        ).execute()

        # Apply formatting in reverse order (to maintain correct indices)
        if formatting_requests:
            print(f"✨ Applying formatting ({len(formatting_requests)} operations)...")
            # Reverse the requests so indices don't shift
            formatting_requests.reverse()

            docs_service.documents().batchUpdate(
                documentId=file_id,
                body={'requests': formatting_requests}
            ).execute()

        # Apply professional document-wide formatting
        print("🎨 Applying professional styling...")
        doc_length = len(plain_text) + 1

        professional_formatting = [
            # Set document to 11pt font, 1.15 line spacing
            {
                'updateTextStyle': {
                    'range': {
                        'startIndex': 1,
                        'endIndex': doc_length
                    },
                    'textStyle': {
                        'fontSize': {
                            'magnitude': 11,
                            'unit': 'PT'
                        },
                        'weightedFontFamily': {
                            'fontFamily': 'Calibri'
                        }
                    },
                    'fields': 'fontSize,weightedFontFamily'
                }
            },
            # Set line spacing
            {
                'updateParagraphStyle': {
                    'range': {
                        'startIndex': 1,
                        'endIndex': doc_length
                    },
                    'paragraphStyle': {
                        'lineSpacing': 115,
                        'spaceAbove': {
                            'magnitude': 6,
                            'unit': 'PT'
                        },
                        'spaceBelow': {
                            'magnitude': 6,
                            'unit': 'PT'
                        }
                    },
                    'fields': 'lineSpacing,spaceAbove,spaceBelow'
                }
            }
        ]

        # Apply custom heading styling
        # Find all headings and style them
        doc_structure = docs_service.documents().get(documentId=file_id).execute()

        for element in doc_structure.get('body', {}).get('content', []):
            if 'paragraph' in element:
                paragraph = element['paragraph']
                style = paragraph.get('paragraphStyle', {}).get('namedStyleType', '')

                if style == 'HEADING_1':
                    # Title heading: 18pt, black, bold
                    start_index = element['startIndex']
                    end_index = element['endIndex']

                    # Only add if range is not empty
                    if end_index - 1 > start_index:
                        professional_formatting.append({
                            'updateTextStyle': {
                                'range': {
                                    'startIndex': start_index,
                                    'endIndex': end_index - 1  # Exclude the newline
                                },
                                'textStyle': {
                                    'fontSize': {
                                        'magnitude': 18,
                                        'unit': 'PT'
                                    },
                                    'bold': True,
                                    'foregroundColor': {
                                        'color': {
                                            'rgbColor': {
                                                'red': 0.0,
                                                'green': 0.0,
                                                'blue': 0.0
                                            }
                                        }
                                    }
                                },
                                'fields': 'fontSize,bold,foregroundColor'
                            }
                        })

                elif style == 'HEADING_3':
                    # Category headings: 13pt, black, bold
                    start_index = element['startIndex']
                    end_index = element['endIndex']

                    # Only add if range is not empty
                    if end_index - 1 > start_index:
                        professional_formatting.append({
                            'updateTextStyle': {
                                'range': {
                                    'startIndex': start_index,
                                    'endIndex': end_index - 1  # Exclude the newline
                                },
                                'textStyle': {
                                    'fontSize': {
                                        'magnitude': 13,
                                        'unit': 'PT'
                                    },
                                    'bold': True,
                                    'foregroundColor': {
                                        'color': {
                                            'rgbColor': {
                                                'red': 0.0,
                                                'green': 0.0,
                                                'blue': 0.0
                                            }
                                        }
                                    }
                                },
                                'fields': 'fontSize,bold,foregroundColor'
                            }
                        })

        docs_service.documents().batchUpdate(
            documentId=file_id,
            body={'requests': professional_formatting}
        ).execute()

        # Get the document URL
        file_info = drive_service.files().get(
            fileId=file_id,
            fields='webViewLink'
        ).execute()
        doc_url = file_info.get('webViewLink')

        # Make document accessible (optional)
        if share:
            try:
                drive_service.permissions().create(
                    fileId=file_id,
                    body={
                        'type': 'anyone',
                        'role': 'reader'
                    }
                ).execute()
                print("🔓 Document set to 'anyone with link can view'")
            except Exception as e:
                print(f"⚠️  Could not set permissions (doc is private): {e}")

        print(f"\n✅ Success!")
        print(f"🔗 Google Doc URL: {doc_url}")

        return doc_url

    except HttpError as e:
        if 'SERVICE_DISABLED' in str(e):
            print(f"\n❌ Google Drive API is not enabled.")
            print(f"📋 Enable it here: https://console.developers.google.com/apis/api/drive.googleapis.com")
        else:
            print(f"❌ Google API error: {e}")
        raise
    except Exception as e:
        print(f"❌ Error: {e}")
        raise


def main():
    """Main entry point"""
    import argparse

    parser = argparse.ArgumentParser(
        description="Upload a file to Google Drive as a Google Doc"
    )
    parser.add_argument(
        "file_path",
        help="Path to the file to upload"
    )
    parser.add_argument(
        "--title",
        help="Title for the Google Doc (defaults to filename)",
        default=None
    )
    parser.add_argument(
        "--private",
        action="store_true",
        help="Keep document private (default is to share with 'anyone with link')"
    )

    args = parser.parse_args()

    try:
        doc_url = upload_to_drive(args.file_path, args.title, share=not args.private)
        print(f"\n📋 Copy this URL: {doc_url}")
        return 0
    except Exception as e:
        print(f"\n💥 Failed: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
