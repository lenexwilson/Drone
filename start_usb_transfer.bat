@echo off
echo =================================
echo  Setting up USB Image Transfer
echo =================================

REM Use local ADB
set ADB="c:\Users\lenex\OneDrive\Desktop\Subhalakhsmi\adb_tools\platform-tools\adb.exe"

echo.
echo 0. Cleaning up old server process...
for /f "tokens=5" %%a in ('netstat -aon ^| findstr :5001') do (
    echo Killing PID %%a...
    taskkill /f /pid %%a >nul 2>&1
)
timeout /t 2 /nobreak >nul
echo Old server cleaned (if any).

echo.
echo 1. Checking for connected device...
%ADB% devices

echo.
echo 2. Configuring Port Forwarding (Reverse)...
%ADB% reverse tcp:5001 tcp:5001

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo [ERROR] Failed to configure ADB. 
    echo Please make sure:
    echo  - Phone is connected via USB
    echo  - USB Debugging is ON
    echo  - You accepted the authorization on the phone screen
    pause
    exit /b
)

echo.
echo [SUCCESS] ADB Configured! 
echo Phone (localhost:5001) is now mapped to Laptop (localhost:5001)

echo.
echo 3. Starting Image Receiver...
python image_receiver.py
pause
