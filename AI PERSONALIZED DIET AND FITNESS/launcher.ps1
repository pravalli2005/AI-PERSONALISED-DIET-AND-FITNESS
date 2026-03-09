# PowerShell Helper Script for AI Diet & Fitness Backend
# Run with: powershell -ExecutionPolicy Bypass -File launcher.ps1

function Show-Menu {
    Clear-Host
    Write-Host "════════════════════════════════════════════════════════" -ForegroundColor Cyan
    Write-Host "   AI PERSONALIZED DIET & FITNESS PLANNER" -ForegroundColor Green -NoNewline
    Write-Host " 🏋️" -ForegroundColor Yellow
    Write-Host "   Backend Launcher" -ForegroundColor Cyan
    Write-Host "════════════════════════════════════════════════════════" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "Choose an option:" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "  [1] 🚀 Start Lightweight Backend (Recommended)" -ForegroundColor Green
    Write-Host "  [2] 🔧 Start Flask Backend (Advanced)" -ForegroundColor Green
    Write-Host "  [3] 🌐 Open Frontend in Browser" -ForegroundColor Cyan
    Write-Host "  [4] 📡 Start HTTP Server (Port 3000)" -ForegroundColor Cyan
    Write-Host "  [5] 🧪 Test Backend Connection" -ForegroundColor Magenta
    Write-Host "  [6] 📖 Show Documentation" -ForegroundColor Blue
    Write-Host "  [0] ❌ Exit" -ForegroundColor Red
    Write-Host ""
}

function Start-LightweightBackend {
    Write-Host ""
    Write-Host "🚀 Starting Lightweight Backend..." -ForegroundColor Green
    Write-Host "   Server will run at: http://localhost:5000" -ForegroundColor Cyan
    Write-Host "   Press Ctrl+C to stop" -ForegroundColor Yellow
    Write-Host ""
    python app_lightweight.py
}

function Start-FlaskBackend {
    Write-Host ""
    Write-Host "🔧 Starting Flask Backend..." -ForegroundColor Green
    Write-Host "   Installing dependencies..." -ForegroundColor Yellow
    pip install -r requirements.txt -q
    Write-Host "   ✓ Dependencies installed" -ForegroundColor Green
    Write-Host "   Server will run at: http://localhost:5000" -ForegroundColor Cyan
    Write-Host "   Press Ctrl+C to stop" -ForegroundColor Yellow
    Write-Host ""
    python app.py
}

function Open-Frontend {
    Write-Host ""
    Write-Host "🌐 Opening Frontend..." -ForegroundColor Cyan
    $htmlFile = (Get-Item "AI personalised.html").FullName
    Start-Process $htmlFile
    Write-Host "✓ Frontend opened in default browser" -ForegroundColor Green
    Write-Host ""
}

function Start-HTTPServer {
    Write-Host ""
    Write-Host "📡 Starting HTTP Server on Port 3000..." -ForegroundColor Cyan
    Write-Host "   Visit http://localhost:3000 in your browser" -ForegroundColor Yellow
    Write-Host "   Press Ctrl+C to stop" -ForegroundColor Yellow
    Write-Host ""
    python -m http.server 3000
}

function Test-Backend {
    Write-Host ""
    Write-Host "🧪 Testing Backend Connection..." -ForegroundColor Magenta
    Write-Host ""
    
    try {
        $response = Invoke-WebRequest http://localhost:5000/api/health `
            -UseBasicParsing -ErrorAction Stop
        
        Write-Host "✓ Backend is running!" -ForegroundColor Green
        Write-Host "  Status Code: $($response.StatusCode)" -ForegroundColor Cyan
        Write-Host "  Response:" -ForegroundColor Yellow
        $response.Content | ConvertFrom-Json | Format-Table
        
        Write-Host ""
        Write-Host "💡 Tip: Open frontend and submit the form to test full integration" -ForegroundColor Cyan
    }
    catch {
        Write-Host "✗ Backend is NOT running!" -ForegroundColor Red
        Write-Host "  Error: $($_.Exception.Message)" -ForegroundColor Yellow
        Write-Host ""
        Write-Host "💡 Solution: Start backend first using option [1] or [2]" -ForegroundColor Cyan
    }
    
    Write-Host ""
    Write-Host "Press Enter to continue..."
    Read-Host | Out-Null
}

function Show-Docs {
    Write-Host ""
    Write-Host "📖 Documentation Files Available:" -ForegroundColor Blue
    Write-Host ""
    Write-Host "  1. QUICK_START.md     - Get started in 2 minutes" -ForegroundColor Cyan
    Write-Host "  2. README.md          - Complete documentation" -ForegroundColor Cyan
    Write-Host "  3. SETUP_GUIDE.md     - Detailed troubleshooting" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "Open with: Notepad filename.md" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Press Enter to continue..."
    Read-Host | Out-Null
}

# Main loop
do {
    Show-Menu
    $choice = Read-Host "Enter your choice"
    
    switch ($choice) {
        "1" { Start-LightweightBackend }
        "2" { Start-FlaskBackend }
        "3" { Open-Frontend }
        "4" { Start-HTTPServer }
        "5" { Test-Backend }
        "6" { Show-Docs }
        "0" { 
            Write-Host ""
            Write-Host "👋 Goodbye! Happy coding!" -ForegroundColor Green
            exit
        }
        default {
            Write-Host ""
            Write-Host "Invalid choice. Please try again." -ForegroundColor Red
            Start-Sleep -Seconds 2
        }
    }
} while ($true)
