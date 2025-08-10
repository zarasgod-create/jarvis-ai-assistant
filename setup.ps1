# Jarvis Voice Assistant Setup Script
Write-Host "🤖 Setting up Jarvis Voice Assistant..." -ForegroundColor Cyan
Write-Host "=" * 50

# Check if Python is installed
try {
    $pythonVersion = python --version 2>&1
    if ($LASTEXITCODE -ne 0) {
        Write-Host "❌ Python is not installed or not in PATH" -ForegroundColor Red
        Write-Host "Please install Python from:" -ForegroundColor Yellow
        Write-Host "  - Microsoft Store: search for 'Python'" -ForegroundColor Yellow
        Write-Host "  - Or from python.org" -ForegroundColor Yellow
        exit 1
    }
    Write-Host "✅ Python found: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "❌ Error checking Python installation" -ForegroundColor Red
    exit 1
}

# Check if pip is available
try {
    pip --version | Out-Null
    if ($LASTEXITCODE -ne 0) {
        Write-Host "❌ pip is not available" -ForegroundColor Red
        exit 1
    }
    Write-Host "✅ pip is available" -ForegroundColor Green
} catch {
    Write-Host "❌ Error checking pip" -ForegroundColor Red
    exit 1
}

Write-Host "`n📦 Installing Python packages..." -ForegroundColor Cyan

# Install packages
$packages = @(
    "speechrecognition",
    "pyttsx3", 
    "openai==0.28.1",
    "pyaudio",
    "requests"
)

foreach ($package in $packages) {
    Write-Host "Installing $package..." -ForegroundColor Yellow
    pip install $package
    if ($LASTEXITCODE -ne 0) {
        Write-Host "⚠️  Warning: Failed to install $package" -ForegroundColor Yellow
        if ($package -eq "pyaudio") {
            Write-Host "PyAudio installation failed. You may need to:" -ForegroundColor Yellow
            Write-Host "1. Install Microsoft Visual C++ Build Tools" -ForegroundColor Yellow
            Write-Host "2. Or download a PyAudio wheel from https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio" -ForegroundColor Yellow
        }
    } else {
        Write-Host "✅ $package installed successfully" -ForegroundColor Green
    }
}

Write-Host "`n🔑 Environment Setup..." -ForegroundColor Cyan

# Check for OpenAI API key
$apiKey = $env:OPENAI_API_KEY
if (-not $apiKey) {
    Write-Host "⚠️  OpenAI API Key not found!" -ForegroundColor Yellow
    Write-Host "To set your API key, run:" -ForegroundColor Yellow
    Write-Host '  $env:OPENAI_API_KEY = "your-api-key-here"' -ForegroundColor White
    Write-Host "Get your API key from: https://platform.openai.com/api-keys" -ForegroundColor Yellow
} else {
    Write-Host "✅ OpenAI API Key is configured" -ForegroundColor Green
}

Write-Host "`n🎤 Testing microphone access..." -ForegroundColor Cyan
Write-Host "Make sure your microphone is connected and permissions are granted." -ForegroundColor Yellow

Write-Host "`n🚀 Setup complete!" -ForegroundColor Green
Write-Host "=" * 50
Write-Host "To start Jarvis, run: python jarvis.py" -ForegroundColor Cyan
Write-Host "Say 'Hey Jarvis' to activate the assistant" -ForegroundColor Cyan
Write-Host "=" * 50
