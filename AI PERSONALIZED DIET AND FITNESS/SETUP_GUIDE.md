# 🔧 Flask Backend Setup Guide

## Issue: Python Environment Configuration

Your system has a configuration issue with pip/conda. Here are solutions:

## ✅ Solution 1: Fresh Python Installation (Recommended)

### For Windows:

1. **Download Python** from https://www.python.org/downloads/ (3.9 or later)
   - ⚠️ During installation, **CHECK** "Add Python to PATH"
   - Click "Install Now" or customize if you know what you're doing

2. **Verify Installation**
   ```powershell
   python --version
   pip --version
   ```

3. **Install Flask & CORS**
   ```powershell
   pip install Flask Flask-CORS
   ```

4. **Run the Backend**
   ```powershell
   cd "c:\Users\Pravallika\OneDrive\Desktop\AI PERSONALIZED DIET AND FITNESS"
   python app.py
   ```

---

## ✅ Solution 2: Quick Fix (If you have admin issues)

```powershell
# Run PowerShell as Administrator, then:

cd "c:\Users\Pravallika\OneDrive\Desktop\AI PERSONALIZED DIET AND FITNESS"

# Upgrade pip
python -m pip install --upgrade pip

# Install packages
python -m pip install Flask Flask-CORS
```

---

## ✅ Solution 3: Use Virtual Environment (Best Practice)

```powershell
# Navigate to your project
cd "c:\Users\Pravallika\OneDrive\Desktop\AI PERSONALIZED DIET AND FITNESS"

# Create virtual environment
python -m venv venv

# Activate it
.\venv\Scripts\Activate.ps1

# If above fails, try:
# venv\Scripts\activate.bat

# Install packages
pip install -r requirements.txt

# Run Flask
python app.py
```

---

## 🧪 Test Your Setup

Once Flask is running, test it in another terminal:

```powershell
# Test 1: Health Check
curl http://localhost:5000/api/health

# Test 2: Send Recommendation Request (PowerShell)
$body = @{
    user_data = @{
        name = "Test User"
        gender = "male"
        age = 25
        height = 175
        weight = 70
        targetWeight = 65
        activityLevel = "moderate"
        fitnessGoal = "weightLoss"
        dietaryPreference = "omnivore"
        allergies = ""
        medicalConditions = ""
        mealsPerDay = 3
        workoutType = "mixed"
    }
} | ConvertTo-Json

Invoke-WebRequest -Uri "http://localhost:5000/api/recommend" `
  -ContentType "application/json" `
  -Method POST `
  -Body $body
```

---

## 📋 Complete Step-by-Step (Windows PowerShell)

```powershell
# Step 1: Navigate to project
cd "c:\Users\Pravallika\OneDrive\Desktop\AI PERSONALIZED DIET AND FITNESS"

# Step 2: Create & activate virtual environment
python -m venv venv
.\venv\Scripts\Activate.ps1

# Step 3: Install packages
pip install Flask Flask-CORS

# Step 4: Run Flask
python app.py

# You should see:
# ==================================================
# 🚀 AI Diet & Fitness Backend Starting...
# ==================================================
# 📍 Server running at: http://localhost:5000
# 📋 API Endpoint: http://localhost:5000/api/recommend
# ==================================================
```

---

## 🌐 Access Frontend

While Flask is running, in another terminal/browser:

```powershell
# Option A: Open HTML file directly
Start-Process "c:\Users\Pravallika\OneDrive\Desktop\AI PERSONALIZED DIET AND FITNESS\AI personalised.html"

# Option B: Run local HTTP server (Python 3)
cd "c:\Users\Pravallika\OneDrive\Desktop\AI PERSONALIZED DIET AND FITNESS"
python -m http.server 3000

# Then visit: http://localhost:3000
```

---

## 🔍 Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'flask'"
**Fix:**
```powershell
# Ensure virtual environment is activated
# Check with: (venv) should show at start of terminal line

# If not activated:
.\venv\Scripts\Activate.ps1

# Then install again:
pip install Flask Flask-CORS
```

### Issue: "Port 5000 already in use"
**Fix:** Change port in `app.py` (last line):
```python
# Change from:
app.run(debug=True, host='localhost', port=5000)

# To:
app.run(debug=True, host='localhost', port=5001)

# Then update script.js line 206:
const BACKEND_URL = "http://localhost:5001/api/recommend";
```

### Issue: Frontend can't connect to backend
**Possible causes:**
1. Flask not running
2. Wrong port number
3. CORS issue (shouldn't happen, Flask-CORS is enabled)

**Fix:**
- Check Flask is running and says "Running on http://localhost:5000"
- Open browser to http://localhost:5000/api/health
- Should see: `{"message":"API is running","status":"healthy"}`

---

## 📚 Install Packages Manually (If all else fails)

```powershell
# Download wheels and install manually
cd "c:\Users\Pravallika\OneDrive\Desktop\AI PERSONALIZED DIET AND FITNESS"

# Option 1: Use get-pip
python -m ensurepip --upgrade

# Option 2: Install from wheel
python -m pip install --upgrade pip setuptools wheel

# Then try installing packages again:
python -m pip install Flask Flask-CORS
```

---

## 🎯 Final Checklist

- [ ] Python 3.7+ installed and in PATH
- [ ] `pip --version` works in terminal
- [ ] Navigated to project folder
- [ ] Created virtual environment
- [ ] Activated virtual environment
- [ ] Installed Flask and Flask-CORS
- [ ] `python app.py` runs without errors
- [ ] See "Running on http://localhost:5000"
- [ ] Open HTML file in browser
- [ ] Fill form and click "Generate My Plan"
- [ ] See results appear!

---

## 📞 Still Having Issues?

1. Check Python version: `python --version` (needs 3.7+)
2. Check pip works: `pip --version`
3. Reinstall Python from https://www.python.org with "Add to PATH" checked
4. Close and reopen terminal after Python installation
5. Try in Command Prompt instead of PowerShell

---

**Good luck! You're almost there! 🚀**
