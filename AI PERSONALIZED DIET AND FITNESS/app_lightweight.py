"""
Alternative: Lightweight Python HTTP Server (No external dependencies)
Run this if Flask installation fails
"""

import json
import math
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse
import sys

class RecommendationHandler(BaseHTTPRequestHandler):
    """HTTP Handler for AI Recommendations"""
    
    def do_GET(self):
        """Handle GET requests"""
        if self.path == '/api/health':
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            response = {
                'status': 'healthy',
                'message': 'AI Diet & Fitness Backend is running'
            }
            self.wfile.write(json.dumps(response).encode())
        elif self.path == '/':
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            response = {
                'message': 'AI Personalized Diet & Fitness Planner API',
                'version': '1.0-lightweight',
                'endpoints': {
                    'health': '/api/health (GET)',
                    'recommend': '/api/recommend (POST)'
                }
            }
            self.wfile.write(json.dumps(response).encode())
        else:
            self.send_response(404)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            response = {'error': 'Endpoint not found'}
            self.wfile.write(json.dumps(response).encode())
    
    def do_POST(self):
        """Handle POST requests"""
        if self.path == '/api/recommend':
            content_length = int(self.headers['Content-Length'])
            body = self.rfile.read(content_length).decode('utf-8')
            
            try:
                data = json.loads(body)
                user_data = data.get('user_data', {})
                
                # Get recommendations
                recommendations = calculate_recommendations(user_data)
                
                self.send_response(200)
                self.send_header('Content-Type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                
                response = {
                    'success': True,
                    'message': f'Personalized plan generated for {user_data.get("name")}',
                    'recommendations': recommendations
                }
                self.wfile.write(json.dumps(response).encode())
            
            except Exception as e:
                self.send_response(400)
                self.send_header('Content-Type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                response = {'error': str(e)}
                self.wfile.write(json.dumps(response).encode())
        else:
            self.send_response(404)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            response = {'error': 'Endpoint not found'}
            self.wfile.write(json.dumps(response).encode())
    
    def do_OPTIONS(self):
        """Handle CORS preflight requests"""
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()
    
    def log_message(self, format, *args):
        """Override to customize logging"""
        sys.stderr.write("[%s] %s\n" % (self.log_date_time_string(), format % args))


# ============================================
# CALCULATION FUNCTIONS
# ============================================

def calculate_bmi(height, weight):
    height_m = height / 100
    return round(weight / (height_m ** 2), 1)

def get_bmi_status(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal Weight"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"

def calculate_bmr(gender, weight, height, age):
    if gender.lower() == 'male':
        return 88.362 + (13.397 * weight) + (4.799 * height) - (5.677 * age)
    else:
        return 447.593 + (9.247 * weight) + (3.098 * height) - (4.330 * age)

def calculate_tdee(bmr, activity_level):
    multipliers = {
        'sedentary': 1.2,
        'light': 1.375,
        'moderate': 1.55,
        'intense': 1.725,
        'veryIntense': 1.9
    }
    return bmr * multipliers.get(activity_level, 1.5)

def adjust_calories_for_goal(tdee, fitness_goal):
    if fitness_goal == 'weightLoss':
        return tdee - 500
    elif fitness_goal == 'muscleGain':
        return tdee + 300
    else:
        return tdee

def calculate_macros(calories, fitness_goal, weight):
    if fitness_goal in ['muscleGain', 'weightLoss']:
        protein = weight * 2.2
    else:
        protein = weight * 1.6
    
    fat = (calories * 0.25) / 9
    carbs = (calories - (protein * 4) - (fat * 9)) / 4
    
    return {
        'protein': round(protein),
        'carbs': round(carbs),
        'fat': round(fat)
    }

def generate_diet_plan(user_data, macros):
    fitness_goal = user_data.get('fitnessGoal')
    dietary_preference = user_data.get('dietaryPreference', 'omnivore')
    meals_per_day = user_data.get('mealsPerDay', 3)
    allergies = user_data.get('allergies', '')
    
    food_options = {
        'omnivore': ['Chicken', 'Fish', 'Eggs', 'Beef', 'Turkey'],
        'vegetarian': ['Paneer', 'Yogurt', 'Lentils', 'Chickpeas', 'Tofu'],
        'vegan': ['Lentils', 'Chickpeas', 'Tofu', 'Tempeh', 'Hemp seeds'],
        'keto': ['Chicken', 'Fish', 'Beef', 'Eggs'],
        'halal': ['Halal Chicken', 'Halal Beef', 'Fish', 'Eggs']
    }
    
    proteins = food_options.get(dietary_preference, food_options['omnivore'])
    diet_items = []
    
    if fitness_goal == 'weightLoss':
        diet_items.append(f"Eat {', '.join(proteins)} for lean protein")
        diet_items.append("Include broccoli, spinach, carrots, bell peppers, green beans")
        diet_items.append("Avoid sugary drinks and processed foods")
        diet_items.append("Drink 2.5-3 liters of water daily")
    elif fitness_goal == 'muscleGain':
        diet_items.append(f"High protein: {macros['protein']}g daily")
        diet_items.append(f"Include {', '.join(proteins)}")
        diet_items.append("Complex carbs: brown rice, oats, sweet potato, whole wheat bread")
        diet_items.append("Eat calorie surplus meals")
    elif fitness_goal == 'endurance':
        diet_items.append("Focus on complex carbohydrates for energy")
        diet_items.append("Include brown rice, oats, sweet potato")
        diet_items.append("Timing: Carbs 2-3 hours before workout")
        diet_items.append("Post-workout: Protein + carbs within 30 mins")
    else:
        diet_items.append(f"Balanced: Protein {macros['protein']}g, Carbs {macros['carbs']}g, Fat {macros['fat']}g")
        diet_items.append(f"Include {', '.join(proteins)}")
        diet_items.append("Add vegetables and whole grains")
        diet_items.append("Maintain consistent meal timing")
    
    if meals_per_day >= 3:
        diet_items.append(f"Spread into {meals_per_day} meals throughout day")
    
    if allergies:
        diet_items.append(f"⚠️ Avoid: {allergies}")
    
    return diet_items

def generate_workout_plan(user_data):
    fitness_goal = user_data.get('fitnessGoal')
    activity_level = user_data.get('activityLevel', 'moderate')
    
    frequency_map = {
        'sedentary': 3, 'light': 3, 'moderate': 4, 'intense': 5, 'veryIntense': 5
    }
    frequency = frequency_map.get(activity_level, 3)
    
    workout_items = []
    
    if fitness_goal == 'weightLoss':
        workout_items.append(f"{frequency} days/week mixed cardio & strength")
        workout_items.append("20-30 mins cardio (running, cycling, swimming)")
        workout_items.append("20 mins resistance training")
        workout_items.append("HIIT sessions 2x per week")
        workout_items.append("Active rest: Walking, stretching, yoga")
    elif fitness_goal == 'muscleGain':
        workout_items.append("5-6 days/week strength training:")
        workout_items.append("• Day 1: Chest & Triceps")
        workout_items.append("• Day 2: Back & Biceps")
        workout_items.append("• Day 3: Legs")
        workout_items.append("• Day 4: Shoulders & Abs")
        workout_items.append("10-12 reps, 3-4 sets per exercise")
    elif fitness_goal == 'endurance':
        workout_items.append("4-5 days/week endurance training:")
        workout_items.append("Long-distance running/cycling 2x weekly")
        workout_items.append("Tempo workouts")
        workout_items.append("Interval training 1-2x weekly")
    else:
        workout_items.append(f"{min(frequency, 4)} days/week varied exercise")
        workout_items.append("30 mins cardio")
        workout_items.append("Strength training 2-3x weekly")
        workout_items.append("Flexibility work daily")
    
    workout_items.append("Always: 5 mins warm-up + 5 mins cool-down")
    workout_items.append("Rest 1-2 days per week")
    
    return workout_items

def calculate_progress_timeline(user_data):
    weight = user_data.get('weight', 0)
    target = user_data.get('targetWeight', 0)
    goal = user_data.get('fitnessGoal')
    
    diff = abs(weight - target)
    
    if goal == 'weightLoss':
        weeks = math.ceil(diff / 0.5)
        months = math.ceil(weeks / 4)
        return f"Expected to reach target in {weeks} weeks (~{months} months)"
    elif goal == 'muscleGain':
        return "Building muscle takes 8-12 weeks for visible results"
    else:
        return "Results visible in 4-6 weeks"

def calculate_recommendations(user_data):
    """Main calculation function"""
    try:
        height = int(user_data.get('height', 175))
        weight = int(user_data.get('weight', 70))
        age = int(user_data.get('age', 25))
        gender = user_data.get('gender', 'male')
        activity_level = user_data.get('activityLevel', 'moderate')
        fitness_goal = user_data.get('fitnessGoal', 'maintenance')
        
        bmi = calculate_bmi(height, weight)
        bmi_status = get_bmi_status(bmi)
        bmr = calculate_bmr(gender, weight, height, age)
        tdee = calculate_tdee(bmr, activity_level)
        calories = adjust_calories_for_goal(tdee, fitness_goal)
        macros = calculate_macros(calories, fitness_goal, weight)
        
        diet_plan = generate_diet_plan(user_data, macros)
        workout_plan = generate_workout_plan(user_data)
        timeline = calculate_progress_timeline(user_data)
        
        return {
            'bmi': bmi,
            'bmiStatus': bmi_status,
            'bmr': round(bmr),
            'tdee': round(tdee),
            'recommendedCalories': round(calories),
            'macros': macros,
            'dietPlan': diet_plan,
            'workoutPlan': workout_plan,
            'timeline': timeline,
            'progress': {
                'startDate': 'Today',
                'weeklyCheckup': 'Every Sunday',
                'tracking': 'Take progress photos every 2 weeks',
                'adjustments': 'Reassess plan every 4 weeks'
            }
        }
    except Exception as e:
        raise Exception(f"Calculation error: {str(e)}")


if __name__ == '__main__':
    PORT = 5000
    server = HTTPServer(('localhost', PORT), RecommendationHandler)
    
    print("=" * 50)
    print("🚀 AI Diet & Fitness Backend (Lightweight)")
    print("=" * 50)
    print(f"📍 Server running at: http://localhost:{PORT}")
    print(f"📋 API Endpoint: http://localhost:{PORT}/api/recommend")
    print(f"🏥 Health Check: http://localhost:{PORT}/api/health")
    print("=" * 50)
    print("⚠️  No external dependencies required!")
    print("📌 Press Ctrl+C to stop server")
    print("=" * 50)
    
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n\n🛑 Server stopped")
        server.server_close()
