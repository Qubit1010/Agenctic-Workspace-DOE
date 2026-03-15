@echo off
echo ========================================
echo Gmail MCP Server Setup Script
echo ========================================
echo.

echo Step 1: Opening Google Cloud Console...
echo Please complete the OAuth setup in your browser.
echo.
start https://console.cloud.google.com/apis/credentials

echo.
echo Step 2: Checking for credentials file...
set GMAIL_DIR=%USERPROFILE%\.gmail-mcp
set CRED_FILE=%GMAIL_DIR%\gcp-oauth.keys.json

if not exist "%GMAIL_DIR%" (
    echo Creating Gmail MCP directory...
    mkdir "%GMAIL_DIR%"
)

if not exist "%CRED_FILE%" (
    echo.
    echo ⚠️  CREDENTIALS FILE NOT FOUND
    echo.
    echo Please download your OAuth credentials from Google Cloud Console
    echo and save them to: %CRED_FILE%
    echo.
    echo After saving the file, press any key to continue...
    pause >nul
)

if exist "%CRED_FILE%" (
    echo ✓ Credentials file found!
    echo.
    echo Step 3: Running authentication...
    echo This will open your browser for Google OAuth.
    echo.
    npx @gongrzhe/server-gmail-autoauth-mcp auth

    if %ERRORLEVEL% EQU 0 (
        echo.
        echo ✓ Authentication successful!
        echo.
        echo Step 4: Adding Gmail MCP to Claude Code...
        claude mcp add --transport stdio gmail -- cmd /c npx -y @gongrzhe/server-gmail-autoauth-mcp

        if %ERRORLEVEL% EQU 0 (
            echo.
            echo ✓ Gmail MCP successfully added to Claude Code!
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
            echo.
        ) else (
            echo ✗ Failed to add MCP server to Claude Code
        )
    ) else (
        echo ✗ Authentication failed
    )
) else (
    echo.
    echo Setup cannot continue without credentials file.
    echo Please follow the instructions in GMAIL_MCP_SETUP.md
)

echo.
echo Press any key to exit...
pause >nul
