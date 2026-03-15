@echo off
echo ========================================
echo Gmail MCP OAuth Fix and Authentication
echo ========================================
echo.

echo Step 1: Adding you as a test user in OAuth consent screen...
echo.
echo IMPORTANT: In the browser tab that just opened:
echo 1. Click "EDIT APP"
echo 2. Scroll to "Test users" section
echo 3. Click "+ ADD USERS"
echo 4. Enter: hassanaleem86@gmail.com
echo 5. Click "ADD"
echo 6. Click "SAVE AND CONTINUE" through all screens
echo.
start https://console.cloud.google.com/apis/credentials/consent
echo.
echo Press any key after you've added yourself as a test user...
pause >nul

echo.
echo Step 2: Checking for any processes on port 3000...
for /f "tokens=5" %%a in ('netstat -ano ^| findstr :3000 ^| findstr LISTENING') do (
    echo Found process %%a using port 3000, stopping it...
    taskkill /F /PID %%a 2>nul
)

echo.
echo Step 3: Running authentication...
echo This will open your browser to authenticate with Google.
echo.
cd "%USERPROFILE%\.gmail-mcp"
npx @gongrzhe/server-gmail-autoauth-mcp auth

if %ERRORLEVEL% EQU 0 (
    echo.
    echo ✓ Authentication successful!
    echo.
    echo Step 4: Adding Gmail MCP to Claude Code...
    claude mcp add --transport stdio gmail -- cmd /c npx -y @gongrzhe/server-gmail-autoauth-mcp

    if %ERRORLEVEL% EQU 0 (
        echo.
        echo ✓ Gmail MCP successfully configured!
        echo.
        echo Step 5: Verifying setup...
        claude mcp list
        echo.
        echo ========================================
        echo ✓ SETUP COMPLETE!
        echo ========================================
        echo.
        echo You can now send emails through Claude Code!
        echo Try: "Send a test email to hassanaleem86@gmail.com"
    )
) else (
    echo.
    echo ✗ Authentication failed. Please check:
    echo 1. You added hassanaleem86@gmail.com as a test user
    echo 2. Your OAuth credentials are in C:\Users\Aleem\.gmail-mcp\
    echo 3. The Gmail API is enabled in Google Cloud Console
)

echo.
echo Press any key to exit...
pause >nul
