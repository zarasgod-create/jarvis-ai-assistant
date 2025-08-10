@echo off
echo 🐍 Installing Python for Jarvis Assistant...
echo.

REM Download Python installer
echo Downloading Python 3.11.9...
powershell -Command "Invoke-WebRequest -Uri 'https://www.python.org/ftp/python/3.11.9/python-3.11.9-amd64.exe' -OutFile 'python-installer.exe'"

if not exist python-installer.exe (
    echo ❌ Failed to download Python installer
    pause
    exit /b 1
)

echo ✅ Download complete!
echo.
echo 🔧 Installing Python...
echo This will install Python with pip and add it to PATH

REM Install Python with default options
python-installer.exe /quiet InstallAllUsers=1 PrependPath=1 Include_test=0

echo.
echo ⏳ Waiting for installation to complete...
timeout /t 10 /nobreak

REM Clean up
del python-installer.exe

echo.
echo 🎉 Python installation complete!
echo You can now run: python --version
echo.
pause
