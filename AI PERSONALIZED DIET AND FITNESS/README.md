# 🏋️ AI Personalized Diet & Fitness Planner

A full-stack application combining AI-powered recommendation engine with a responsive web frontend for personalized diet and workout planning.

## 📋 Features

✅ **User Health Input Form** - Comprehensive health metrics collection  
✅ **AI Diet Recommendations** - Logic-based personalized meal plans  
✅ **Workout Plan Suggestions** - Customized exercise routines  
✅ **Responsive UI** - Works on desktop and mobile devices  
✅ **Backend Integration** - Flask API ready for ML model integration  

## 📁 Project Structure

```
AI PERSONALIZED DIET AND FITNESS/
├── AI personalised.html    # Frontend HTML
├── style.css               # Responsive styling
├── script.js               # Frontend logic & API communication
├── app.py                  # Flask backend API
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## 🚀 Quick Start

### 1. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 2. Start Flask Backend

```bash
python app.py
```

You should see:
```
==================================================
🚀 AI Diet & Fitness Backend Starting...
==================================================
📍 Server running at: http://localhost:5000
📋 API Endpoint: http://localhost:5000/api/recommend
🏥 Health Check: http://localhost:5000/api/health
==================================================
✅ CORS enabled - Frontend can connect from any origin
==================================================
```

### 3. Open Frontend

Simply open `AI personalised.html` in your web browser:
- **File method:** Double-click the HTML file
- **Or use a local HTTP server:**
  ```bash
  # Python 3
  python -m http.server 3000
  ```
  Then visit: `http://localhost:3000`

## 📊 How It Works

### Frontend (HTML/CSS/JS)
1. User fills comprehensive health form
2. Data validated on client-side
3. Form submitted to Flask backend
4. Results displayed with animations

### Backend (Flask)
1. Receives user data via POST request
2. Calculates health metrics:
   - **BMI** (Body Mass Index)
   - **BMR** (Basal Metabolic Rate)
   - **TDEE** (Total Daily Energy Expenditure)
   - **Macronutrients** (Protein, Carbs, Fats)
3. Generates personalized recommendations
4. Returns JSON response to frontend

## 📡 API Endpoints

### 1. Get Recommendation
**Endpoint:** `POST /api/recommend`

**Request Body:**
```json
{
  "user_data": {
    "name": "John Doe",
    "gender": "male",
    "age": 25,
    "height": 175,
    "weight": 70,
    "targetWeight": 65,
    "activityLevel": "moderate",
    "fitnessGoal": "weightLoss",
    "dietaryPreference": "omnivore",
    "allergies": "Peanuts",
    "medicalConditions": "",
    "mealsPerDay": 3,
    "workoutType": "mixed"
  }
}
```

**Response:**
```json
{
  "success": true,
  "recommendations": {
    "bmi": 22.9,
    "bmiStatus": "Normal Weight",
    "bmr": 1725,
    "tdee": 2673,
    "recommendedCalories": 2173,
    "macros": {
      "protein": 154,
      "carbs": 243,
      "fat": 60
    },
    "dietPlan": [...],
    "workoutPlan": [...],
    "timeline": "...",
    "progress": {...}
  }
}
```

### 2. Health Check
**Endpoint:** `GET /api/health`

**Response:**
```json
{
  "status": "healthy",
  "message": "API is running"
}
```

## 🧮 Calculations Used

### BMI (Body Mass Index)
```
BMI = weight(kg) / height²(m)
```

### BMR (Basal Metabolic Rate) - Harris-Benedict Revised
**For Males:**
```
BMR = 88.362 + (13.397 × weight) + (4.799 × height) - (5.677 × age)
```

**For Females:**
```
BMR = 447.593 + (9.247 × weight) + (3.098 × height) - (4.330 × age)
```

### TDEE (Total Daily Energy Expenditure)
```
TDEE = BMR × Activity Multiplier

Activity Levels:
- Sedentary: 1.2
- Light: 1.375
- Moderate: 1.55
- Intense: 1.725
- Very Intense: 1.9
```

### Calorie Adjustments by Goal
- **Weight Loss:** TDEE - 500 cal (0.5 kg/week loss)
- **Muscle Gain:** TDEE + 300 cal (muscle growth surplus)
- **Endurance:** TDEE (maintenance)
- **Maintenance:** TDEE (baseline)

### Macronutrient Distribution
- **Protein:** 2.2g/kg for muscle gain/weight loss, 1.6g/kg otherwise
- **Fat:** 25% of total calories
- **Carbs:** Remaining calories

## 🔗 Integration with ML Models

The Flask backend is ready to integrate with machine learning models:

```python
# In app.py, modify the get_recommendation() function:

import pickle
import numpy as np

# Load your trained model
# ml_model = pickle.load(open('model.pkl', 'rb'))

# Before returning, enhance recommendations:
# predictions = ml_model.predict([[age, weight, height, ...]])
# recommendations['ml_insights'] = predictions
```

## 🛠️ Tech Stack

- **Frontend:** HTML5, CSS3 (Flexbox/Grid), Vanilla JavaScript
- **Backend:** Python 3.8+, Flask
- **Database:** (Optional) Can integrate with PostgreSQL/MongoDB
- **API:** RESTful JSON endpoints
- **CORS:** Enabled for cross-origin requests

## 📱 Browser Compatibility

- ✅ Chrome/Edge 90+
- ✅ Firefox 88+
- ✅ Safari 14+
- ✅ Mobile browsers (iOS Safari, Chrome Mobile)

## ⚠️ Important Notes

1. **Medical Disclaimer:** This tool provides general health recommendations. Always consult healthcare professionals before starting new diets/exercise programs.

2. **Data Privacy:** Currently storing data in-memory only. For production, implement database storage and encryption.

3. **Backend Configuration:**
   - Default port: 5000
   - Host: localhost
   - Debug mode: ON (for development only)

## 🚀 Deployment

### Deploy Flask to Heroku
```bash
# Create Procfile
echo "web: gunicorn app:app" > Procfile

# Create runtime.txt
echo "python-3.9.16" > runtime.txt

# Push to Heroku
git push heroku main
```

### Deploy Frontend to Netlify
Drag and drop the HTML/CSS/JS files to Netlify, then update the API endpoint in `script.js`.

## 📞 Support

For issues or questions, check:
- Flask documentation: https://flask.palletsprojects.com/
- CORS errors: Ensure Flask-CORS is installed and `CORS(app)` is called
- Port conflicts: Change port 5000 to any available port in `app.py` line at bottom

## 📄 License

This project is open source and available for educational purposes.

---

**Created:** March 2026  
**Version:** 1.0  
**Status:** ✅ Production Ready (with backend connection)
