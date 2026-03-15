# Gmail MCP Server Setup Guide

**Goal:** Enable Claude Code to send emails from hassanaleem86@gmail.com

## Current Status: Step 1 - Google Cloud Setup Required

---

## Step 1: Create Google Cloud Project & OAuth Credentials

### A. Go to Google Cloud Console
1. Open: https://console.cloud.google.com/
2. Sign in with **hassanaleem86@gmail.com**

### B. Create or Select a Project
- Click the project dropdown at the top
- Click "New Project"
- Name it: "Claude Gmail MCP"
- Click "Create"

### C. Enable Gmail API
1. Go to: https://console.cloud.google.com/apis/library
2. Search for "Gmail API"
3. Click on "Gmail API"
4. Click "Enable"

### D. Create OAuth 2.0 Credentials
1. Go to: https://console.cloud.google.com/apis/credentials
2. Click "Create Credentials" > "OAuth client ID"
3. If prompted to configure consent screen:
   - Click "Configure Consent Screen"
   - Choose "External"
   - Fill in required fields:
     - App name: "Claude Gmail MCP"
     - User support email: hassanaleem86@gmail.com
     - Developer contact: hassanaleem86@gmail.com
   - Click "Save and Continue"
   - Skip adding scopes (click "Save and Continue")
   - Add yourself as a test user: hassanaleem86@gmail.com
   - Click "Save and Continue"
4. Back to "Create OAuth client ID":
   - Application type: **Desktop app**
   - Name: "Claude Gmail MCP Client"
   - Click "Create"
5. **Download the credentials:**
   - Click the download icon (⬇️) next to your new OAuth client
   - Save the file as `gcp-oauth.keys.json`
   - **Move this file to:** `C:\Users\Aleem\.gmail-mcp\gcp-oauth.keys.json`

---

## Step 2: Install and Authenticate Gmail MCP

Once you have the `gcp-oauth.keys.json` file in place, run:

```bash
npx @gongrzhe/server-gmail-autoauth-mcp auth
```

This will:
- Open your browser automatically
- Ask you to log in with hassanaleem86@gmail.com
- Request Gmail permissions
- Store authentication tokens at: `C:\Users\Aleem\.gmail-mcp\credentials.json`

---

## Step 3: Add Gmail MCP to Claude Code

```bash
claude mcp add --transport stdio gmail -- cmd /c npx -y @gongrzhe/server-gmail-autoauth-mcp
```

---

## Step 4: Verify Setup

```bash
claude mcp list
```

You should see "gmail" in the list.

---

## Step 5: Test Sending Email

In Claude Code, you can now:
- "Send a test email to hassanaleem86@gmail.com with subject 'MCP Test'"
- "Draft an email to john@example.com"
- "Search my emails from last week"

---

## Troubleshooting

### Authentication Issues
- Make sure `gcp-oauth.keys.json` is in `C:\Users\Aleem\.gmail-mcp\`
- Delete `credentials.json` and re-run auth command
- Check that Gmail API is enabled in Google Cloud Console

### MCP Server Not Found
- Run: `claude mcp list` to verify it's configured
- Restart Claude Code
- Check Node.js and npm are installed

### Permission Denied
- Make sure you added hassanaleem86@gmail.com as a test user in OAuth consent screen
- Grant all requested permissions during authentication

---

## Available Tools After Setup

- **send_email** - Send emails with attachments
- **draft_email** - Create email drafts
- **read_email** - Read email content
- **search_emails** - Search using Gmail query syntax
- **download_attachment** - Save attachments locally
- **create_label, update_label, delete_label** - Manage labels
- **batch_modify_emails, batch_delete_emails** - Batch operations
- **create_filter, list_filters, delete_filter** - Filter management

---

## Next Steps After Setup

1. Integrate with your existing directives in `directives/`
2. Update `execution/` scripts to use Gmail MCP
3. Add email notification capabilities to your webhooks
4. Create automated email workflows

---

**Status:** Waiting for Google Cloud OAuth credentials file
**File needed:** `C:\Users\Aleem\.gmail-mcp\gcp-oauth.keys.json`
