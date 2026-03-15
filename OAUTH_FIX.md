# OAuth 403 Error - Fixed!

## What Happened
You got `Error 403: access_denied` because Google requires you to add yourself as a test user when your OAuth app is in "Testing" mode.

## The Fix

I've created a script that will:
1. Open the OAuth consent screen page
2. Guide you to add yourself as a test user
3. Kill any process blocking port 3000
4. Run authentication
5. Configure Claude Code

## Run This Script

```bash
fix_oauth_and_authenticate.bat
```

Or double-click: `fix_oauth_and_authenticate.bat`

## Manual Steps (if you prefer)

### 1. Add Yourself as Test User

Go to: https://console.cloud.google.com/apis/credentials/consent

1. Make sure "Claude Gmail MCP" project is selected
2. Click "EDIT APP"
3. Scroll to "Test users" section
4. Click "+ ADD USERS"
5. Enter: `hassanaleem86@gmail.com`
6. Click "ADD"
7. Click "SAVE AND CONTINUE" through all screens

### 2. Stop Any Process on Port 3000

```bash
# Find process
netstat -ano | findstr :3000

# Kill it (replace XXXXX with the PID from above)
taskkill /F /PID XXXXX
```

### 3. Run Authentication

```bash
cd C:\Users\Aleem\.gmail-mcp
npx @gongrzhe/server-gmail-autoauth-mcp auth
```

This will:
- Open your browser
- Show you the Google sign-in page
- Ask for permissions (this time it should work!)
- Save credentials locally

### 4. Add to Claude Code

```bash
claude mcp add --transport stdio gmail -- cmd /c npx -y @gongrzhe/server-gmail-autoauth-mcp
```

### 5. Verify

```bash
claude mcp list
```

## Why This Happened

Google OAuth apps have three publishing states:

1. **Testing** (your current state) - Only test users can authenticate
2. **In Production** - Requires Google verification (long process)
3. **Internal** - Only for Google Workspace domains

Since you're using a personal Gmail account, "Testing" mode is correct. You just need to add yourself as a test user.

## After Adding Test User

The error will change from:
```
Error 403: access_denied
Claude Gmail MCP has not completed the Google verification process
```

To:
```
✓ Authentication successful!
```

Then you can:
- Send emails from hassanaleem86@gmail.com
- Read your inbox
- Manage labels and filters
- Download attachments
- All through Claude Code!

## Important Notes

- **Test users limit:** Up to 100 test users in Testing mode
- **App stays in Testing mode:** That's fine for personal use
- **Credentials stay local:** OAuth tokens stored at `C:\Users\Aleem\.gmail-mcp\credentials.json`
- **No Google verification needed:** Only required if you want to publish publicly

## Next Time

If you need to add more test users (teammates, etc.):
- Go to the OAuth consent screen
- Add their email addresses as test users
- They can then authenticate with their accounts

---

**Ready?** Run `fix_oauth_and_authenticate.bat` and follow the prompts!
