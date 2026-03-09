# ⚡ QUICK START - Flask Backend Connected

## ✅ Your Backend is Ready!

I've created **TWO** backend options for you:

---

## 🚀 Option 1: Lightweight Backend (NO external packages needed!)

**Best if pip/Flask installation fails**

### Start Server:
```powershell
cd "c:\Users\Pravallika\OneDrive\Desktop\AI PERSONALIZED DIET AND FITNESS"
python app_lightweight.py
```

### You'll see:
```
==================================================
🚀 AI Diet & Fitness Backend (Lightweight)
==================================================
📍 Server running at: http://localhost:5000
📋 API Endpoint: http://localhost:5000/api/recommend
🏥 Health Check: http://localhost:5000/api/health
==================================================
⚠️  No external dependencies required!
📌 Press Ctrl+C to stop server
==================================================
```

---

## 🔧 Option 2: Flask Backend (Full-Featured)

**Better for advanced features and ML integration**

### Installation:
```powershell
cd "c:\Users\Pravallika\OneDrive\Desktop\AI PERSONALIZED DIET AND FITNESS"

# Create virtual environment
python -m venv venv

# Activate it
.\venv\Scripts\Activate.ps1

# Install packages
pip install -r requirements.txt
```

### Start Server:
```powershell
python app.py
```

---

## 🎯 Use Your App

### 1. Start Backend (Terminal 1):
```powershell
python app_lightweight.py
# or
python app.py
```

### 2. Open Frontend (Terminal 2 OR Browser):

**Option A:** Direct in Browser
```powershell
# Just double-click the file:
c:\Users\Pravallika\OneDrive\Desktop\AI PERSONALIZED DIET AND FITNESS\AI personalised.html
```

**Option B:** via HTTP Server
```powershell
cd "c:\Users\Pravallika\OneDrive\Desktop\AI PERSONALIZED DIET AND FITNESS"
python -m http.server 3000

# Then visit: http://localhost:3000
```

### 3. Test Connection
Open a new PowerShell:
```powershell
# Test health check
Invoke-WebRequest http://localhost:5000/api/health -UseBasicParsing

# Should show:
# StatusCode      : 200
# Content        : {"status": "healthy", ...}
```

---

## 📋 What Happens When You Submit Form:

1. **Frontend** (HTML/JS) collects user data
2. **Frontend** sends POST request to `http://localhost:5000/api/recommend`
3. **Backend** calculates:
   - BMI (Body Mass Index)
   - BMR (Basal Metabolic Rate)
   - TDEE (Daily Calorie Needs)
   - Macronutrients (Protein, Carbs, Fat)
4. **Backend** generates:
   - Personalized diet plan
   - Customized workout routine
   - Progress timeline
5. **Frontend** displays results with animations

---

## 🧪 Test Backend with Sample Request

### PowerShell Script:

```powershell
$body = @{
    user_data = @{
        name = "John Doe"
        gender = "male"
        age = 25
        height = 175
        weight = 80
        targetWeight = 75
        activityLevel = "moderate"
        fitnessGoal = "weightLoss"
        dietaryPreference = "omnivore"
        allergies = ""
        medicalConditions = ""
        mealsPerDay = 3
        workoutType = "mixed"
    }
} | ConvertTo-Json

$response = Invoke-WebRequest -Uri http://localhost:5000/api/recommend `
  -Method POST `
  -ContentType "application/json" `
  -Body $body `
  -UseBasicParsing

$response.Content | ConvertFrom-Json | ConvertTo-Json -Depth 5
```

---

## 🔍 Check Frontend-Backend Connection

1. **Open DevTools** in your browser:
   - Press `F12`
   - Go to **Network** tab

2. **Fill form and submit**

3. **Look for `/api/recommend` request:**
   - Status should be **200**
   - Response should show recommendations

4. **If error:**
   - Check backend is running (`python app_lightweight.py`)
   - Check URL in script.js is `http://localhost:5000/api/recommend`
   - Check port 5000 is free

---

## 🛠️ Troubleshooting

| Problem | Solution |
|---------|----------|
| "Connection refused" | Backend not running. Start with `python app_lightweight.py` |
| Port 5000 already in use | Change port in app.py line 180: `port=5001` |
| Frontend won't load | Open HTML file directly or use `python -m http.server 3000` |
| ModuleNotFoundError: Flask | Use `app_lightweight.py` instead (no dependencies) |
| CORS error | Try lightweight version or ensure Flask-CORS is installed |
| Blank results page | Check DevTools Network tab to see error response |

---

## 📁 File Guide

```
AI PERSONALIZED DIET AND FITNESS/
├── AI personalised.html     ← Frontend (open in browser)
├── style.css                ← Styling
├── script.js                ← Frontend logic
├── app.py                   ← Flask backend (requires pip install)
├── app_lightweight.py       ← Alternative lightweight backend ⭐ USE THIS
├── requirements.txt         ← Python dependencies for Flask
├── SETUP_GUIDE.md          ← Detailed setup instructions
├── README.md               ← Full documentation
└── QUICK_START.md          ← This file!
```

---

## 🎉 You're All Set!

1. **Start Backend:** `python app_lightweight.py`
2. **Open Frontend:** Double-click `AI personalised.html`
3. **Fill Form:** Enter your health details
4. **Click Generate:** Get your personalized plan!
5. **See Results:** AI recommendations appear instantly!

---

## 💡 Pro Tips

- **Keep backend running** - Terminal must stay open
- **Check console errors** - Press F12 in browser, look at Console tab
- **Mobile test** - You can access from your phone if on same network
  - Find your computer IP: `ipconfig` (look for IPv4 Address)
  - Visit: `http://YOUR_IP:3000` from phone

---

## 📞 Still Need Help?

1. Check [SETUP_GUIDE.md](SETUP_GUIDE.md) for detailed instructions
2. Check [README.md](README.md) for API documentation
3. Check browser console (F12) for errors
4. Ensure backend terminal shows no errors

---

**🚀 Ready to launch your AI Diet & Fitness Planner!**
