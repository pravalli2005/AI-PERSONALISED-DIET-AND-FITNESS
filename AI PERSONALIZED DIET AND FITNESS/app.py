"""
AI Personalized Diet & Fitness Planner - Flask Backend
Connects with HTML/CSS/JS frontend to provide intelligent recommendations
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import json
import math

app = Flask(__name__)
CORS(app)  # Enable Cross-Origin Resource Sharing

# ============================================
# CALCULATION FUNCTIONS
# ============================================

def calculate_bmi(height, weight):
    """Calculate BMI"""
    height_m = height / 100
    return round(weight / (height_m ** 2), 1)

def get_bmi_status(bmi):
    """Get BMI category"""
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal Weight"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"

def calculate_bmr(gender, weight, height, age):
    """Calculate Basal Metabolic Rate using Harris-Benedict Revised"""
    if gender.lower() == 'male':
        return 88.362 + (13.397 * weight) + (4.799 * height) - (5.677 * age)
    else:
        return 447.593 + (9.247 * weight) + (3.098 * height) - (4.330 * age)

def calculate_tdee(bmr, activity_level):
    """Calculate Total Daily Energy Expenditure"""
    multipliers = {
        'sedentary': 1.2,
        'light': 1.375,
        'moderate': 1.55,
        'intense': 1.725,
        'veryIntense': 1.9
    }
    return bmr * multipliers.get(activity_level, 1.5)

def adjust_calories_for_goal(tdee, fitness_goal):
    """Adjust calorie intake based on fitness goal"""
    if fitness_goal == 'weightLoss':
        return tdee - 500  # 500 calorie deficit
    elif fitness_goal == 'muscleGain':
        return tdee + 300  # 300 calorie surplus
    elif fitness_goal == 'endurance':
        return tdee  # Maintenance
    else:
        return tdee  # Maintenance

def calculate_macros(calories, fitness_goal, weight):
    """Calculate macronutrient distribution"""
    # Protein: Higher for muscle gain and weight loss
    if fitness_goal in ['muscleGain', 'weightLoss']:
        protein = weight * 2.2
    else:
        protein = weight * 1.6
    
    # Fat: 25% of calories
    fat = (calories * 0.25) / 9
    
    # Carbs: Remaining calories
    carbs = (calories - (protein * 4) - (fat * 9)) / 4
    
    return {
        'protein': round(protein),
        'carbs': round(carbs),
        'fat': round(fat)
    }

def get_diet_food_options(dietary_preference):
    """Get food recommendations based on dietary preference"""
    options = {
        'omnivore': {
            'proteins': ['Chicken', 'Fish', 'Eggs', 'Beef', 'Turkey'],
            'vegetables': 'broccoli, spinach, carrots, bell peppers, green beans',
            'carbs': 'brown rice, oats, sweet potato, whole wheat bread, quinoa',
            'dairy': 'Greek yogurt, milk, cheese'
        },
        'vegetarian': {
            'proteins': ['Paneer', 'Yogurt', 'Lentils', 'Chickpeas', 'Tofu'],
            'vegetables': 'broccoli, spinach, carrots, bell peppers, green beans',
            'carbs': 'brown rice, oats, sweet potato, whole wheat bread, quinoa',
            'dairy': 'Greek yogurt, milk, cheese'
        },
        'vegan': {
            'proteins': ['Lentils', 'Chickpeas', 'Tofu', 'Tempeh', 'Hemp seeds'],
            'vegetables': 'broccoli, spinach, carrots, bell peppers, green beans',
            'carbs': 'brown rice, oats, sweet potato, whole wheat bread, quinoa',
            'dairy': 'Almond milk, soy milk, nutritional yeast'
        },
        'keto': {
            'proteins': ['Chicken', 'Fish', 'Beef', 'Eggs'],
            'vegetables': 'leafy greens, zucchini, avocado, cauliflower',
            'carbs': 'Minimal carbs, focus on healthy fats',
            'dairy': 'Full-fat yogurt, cheese, butter'
        },
        'halal': {
            'proteins': ['Halal Chicken', 'Halal Beef', 'Fish', 'Eggs'],
            'vegetables': 'broccoli, spinach, carrots, bell peppers, green beans',
            'carbs': 'brown rice, oats, sweet potato, whole wheat bread, quinoa',
            'dairy': 'Halal milk, yogurt, cheese'
        }
    }
    return options.get(dietary_preference, options['omnivore'])

def generate_diet_plan(user_data, macros):
    """Generate personalized diet plan"""
    fitness_goal = user_data.get('fitnessGoal')
    dietary_preference = user_data.get('dietaryPreference')
    meals_per_day = user_data.get('mealsPerDay')
    allergies = user_data.get('allergies', '')
    
    food_options = get_diet_food_options(dietary_preference)
    diet_items = []
    
    if fitness_goal == 'weightLoss':
        diet_items.append(f"Eat {', '.join(food_options['proteins'])} for lean protein")
        diet_items.append(f"Include {food_options['vegetables']}")
        diet_items.append("Avoid sugary drinks and processed foods")
        diet_items.append("Drink 2.5-3 liters of water daily")
    elif fitness_goal == 'muscleGain':
        diet_items.append(f"High protein intake: {macros['protein']}g daily")
        diet_items.append(f"Include {', '.join(food_options['proteins'])}")
        diet_items.append(f"Complex carbs: {food_options['carbs']}")
        diet_items.append("Eat calorie surplus meals")
    elif fitness_goal == 'endurance':
        diet_items.append("Focus on complex carbohydrates for energy")
        diet_items.append(f"Include {food_options['carbs']}")
        diet_items.append("Timing: Carbs 2-3 hours before workout")
        diet_items.append("Post-workout: Protein + carbs within 30 mins")
    else:  # maintenance
        diet_items.append(f"Balanced diet: Protein {macros['protein']}g, Carbs {macros['carbs']}g, Fat {macros['fat']}g")
        diet_items.append(f"Include {', '.join(food_options['proteins'])}")
        diet_items.append(f"Add {food_options['vegetables']}")
        diet_items.append("Maintain consistent meal timing")
    
    if meals_per_day >= 3:
        diet_items.append(f"Spread into {meals_per_day} balanced meals throughout the day")
    
    if allergies:
        diet_items.append(f"⚠️ Avoid: {allergies}")
    
    return diet_items

def generate_workout_plan(user_data):
    """Generate personalized workout plan"""
    fitness_goal = user_data.get('fitnessGoal')
    activity_level = user_data.get('activityLevel')
    
    # Determine frequency
    frequency_map = {
        'sedentary': 3,
        'light': 3,
        'moderate': 4,
        'intense': 5,
        'veryIntense': 5
    }
    frequency = frequency_map.get(activity_level, 3)
    
    workout_items = []
    
    if fitness_goal == 'weightLoss':
        workout_items.append(f"{frequency} days per week of mixed cardio & strength")
        workout_items.append("20-30 mins cardio (running, cycling, swimming)")
        workout_items.append("20 mins resistance training (weights or bodyweight)")
        workout_items.append("HIIT sessions 2x per week for fat burning")
        workout_items.append("Active rest days: Walking, stretching, yoga")
    elif fitness_goal == 'muscleGain':
        workout_items.append("5-6 days/week strength training split:")
        workout_items.append("• Day 1: Chest & Triceps")
        workout_items.append("• Day 2: Back & Biceps")
        workout_items.append("• Day 3: Legs")
        workout_items.append("• Day 4: Shoulders & Abs")
        workout_items.append("10-12 reps, 3-4 sets per exercise")
        workout_items.append("Rest 48 hours between muscle groups")
    elif fitness_goal == 'endurance':
        workout_items.append("4-5 days per week endurance training:")
        workout_items.append("Long-distance running/cycling 2x weekly")
        workout_items.append("Tempo workouts (sustained effort)")
        workout_items.append("Interval training 1-2x weekly")
        workout_items.append("Flexibility & strength 2x weekly (prevent injury)")
    else:  # maintenance
        frequency = min(frequency, 4)
        workout_items.append(f"{frequency} days per week of varied exercise")
        workout_items.append("30 mins cardio (walking, jogging, cycling)")
        workout_items.append("Strength training 2-3x weekly (6-8 exercises)")
        workout_items.append("Flexibility work: Yoga or stretching daily")
    
    workout_items.append("Always: 5 mins warm-up + 5 mins cool-down")
    workout_items.append("Rest 1-2 days per week for recovery")
    
    return workout_items

def calculate_progress_timeline(user_data):
    """Calculate expected progress timeline"""
    weight = user_data.get('weight')
    target_weight = user_data.get('targetWeight')
    fitness_goal = user_data.get('fitnessGoal')
    
    weight_diff = abs(weight - target_weight)
    
    if fitness_goal == 'weightLoss':
        weeks_needed = math.ceil(weight_diff / 0.5)  # 0.5 kg per week
        months = math.ceil(weeks_needed / 4)
        return f"Expected to reach target in {weeks_needed} weeks (~{months} months) (Assuming 0.5 kg/week loss)"
    elif fitness_goal == 'muscleGain':
        weeks_needed = math.ceil(weight_diff / 0.25) * 2
        return f"Building muscle takes 8-12 weeks for visible results. Target goal: {weeks_needed}+ weeks with consistent training"
    else:
        return "Results visible in 4-6 weeks with consistent effort"

# ============================================
# FLASK ROUTES
# ============================================

@app.route('/api/recommend', methods=['POST'])
def get_recommendation():
    """
    Main endpoint to receive user data and return personalized recommendations
    """
    try:
        data = request.json
        user_data = data.get('user_data', {})
        
        # Validate essential fields
        required_fields = ['name', 'age', 'height', 'weight', 'gender', 'activityLevel', 'fitnessGoal']
        for field in required_fields:
            if field not in user_data or not user_data[field]:
                return jsonify({
                    'error': f'Missing required field: {field}'
                }), 400
        
        # Extract user data
        height = int(user_data.get('height'))
        weight = int(user_data.get('weight'))
        age = int(user_data.get('age'))
        gender = user_data.get('gender')
        activity_level = user_data.get('activityLevel')
        fitness_goal = user_data.get('fitnessGoal')
        
        # Calculate metrics
        bmi = calculate_bmi(height, weight)
        bmi_status = get_bmi_status(bmi)
        bmr = calculate_bmr(gender, weight, height, age)
        tdee = calculate_tdee(bmr, activity_level)
        calories = adjust_calories_for_goal(tdee, fitness_goal)
        macros = calculate_macros(calories, fitness_goal, weight)
        
        # Generate plans
        diet_plan = generate_diet_plan(user_data, macros)
        workout_plan = generate_workout_plan(user_data)
        timeline = calculate_progress_timeline(user_data)
        
        # Build response
        recommendations = {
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
                'weeklyCheckup': 'Every Sunday - weigh yourself and measure progress',
                'tracking': 'Take progress photos every 2 weeks',
                'adjustments': 'Reassess plan every 4 weeks'
            }
        }
        
        return jsonify({
            'success': True,
            'message': f'Personalized plan generated for {user_data.get("name")}',
            'recommendations': recommendations
        }), 200
    
    except Exception as e:
        return jsonify({
            'error': str(e),
            'message': 'An error occurred while generating recommendations'
        }), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'message': 'AI Diet & Fitness Backend is running'
    }), 200

@app.route('/', methods=['GET'])
def home():
    """Home endpoint"""
    return jsonify({
        'message': 'AI Personalized Diet & Fitness Planner API',
        'version': '1.0',
        'endpoints': {
            'health': '/api/health (GET)',
            'recommend': '/api/recommend (POST)'
        }
    }), 200

# ============================================
# ERROR HANDLERS
# ============================================

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Endpoint not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Internal server error'}), 500

# ============================================
# RUN SERVER
# ============================================

if __name__ == '__main__':
    print("=" * 50)
    print("🚀 AI Diet & Fitness Backend Starting...")
    print("=" * 50)
    print("📍 Server running at: http://localhost:5000")
    print("📋 API Endpoint: http://localhost:5000/api/recommend")
    print("🏥 Health Check: http://localhost:5000/api/health")
    print("=" * 50)
    print("✅ CORS enabled - Frontend can connect from any origin")
    print("=" * 50)
    
    app.run(debug=True, host='localhost', port=5000)
