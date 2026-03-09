// ============================================
// AI DIET & FITNESS RECOMMENDER SYSTEM
// Backend Ready - Can connect to Flask/FastAPI
// ============================================

const fitnessForm = document.getElementById("fitnessForm");
const resultSection = document.getElementById("resultSection");
const resultDiv = document.getElementById("result");

// Form submission handler
fitnessForm.addEventListener("submit", async function(e) {
    e.preventDefault();
    
    // Collect form data
    const userData = collectFormData();
    
    // Validate data
    if (!validatedUserData(userData)) {
        showError("Please fill all required fields correctly.");
        return;
    }
    
    // Show loading state
    resultDiv.innerHTML = '<p style="text-align: center; color: #667eea; font-weight: bold;">⏳ Generating your personalized plan...</p>';
    resultSection.style.display = 'block';
    
    // Calculate recommendations (Logic-based AI)
    const recommendations = calculateRecommendations(userData);
    
    // Try to send to backend if available
    try {
        const backendData = await sendToBackend(userData, recommendations);
        displayResults(userData, backendData);
    } catch (error) {
        // Fallback to local recommendations if backend unavailable
        console.log("Backend unavailable, using local calculations");
        displayResults(userData, recommendations);
    }
});

// ============================================
// DATA COLLECTION
// ============================================
function collectFormData() {
    return {
        name: document.getElementById("name").value.trim(),
        gender: document.getElementById("gender").value,
        age: parseInt(document.getElementById("age").value),
        height: parseInt(document.getElementById("height").value),
        weight: parseInt(document.getElementById("weight").value),
        targetWeight: parseInt(document.getElementById("targetWeight").value),
        activityLevel: document.getElementById("activityLevel").value,
        fitnessGoal: document.getElementById("fitnessGoal").value,
        dietaryPreference: document.getElementById("dietaryPreference").value,
        allergies: document.getElementById("allergies").value.trim(),
        medicalConditions: document.getElementById("medicalConditions").value.trim(),
        mealsPerDay: parseInt(document.getElementById("mealsPerDay").value),
        workoutType: document.getElementById("workoutType").value
    };
}

// ============================================
// VALIDATION
// ============================================
function validatedUserData(data) {
    if (!data.name || data.age < 13 || data.height < 100 || data.weight < 30) {
        return false;
    }
    if (!data.gender || !data.activityLevel || !data.fitnessGoal || !data.dietaryPreference || !data.workoutType) {
        return false;
    }
    return true;
}

// ============================================
// CALCULATION ENGINE (Logic-based AI)
// ============================================
function calculateRecommendations(userData) {
    // Calculate BMI
    const bmi = calculateBMI(userData.height, userData.weight);
    const bmiStatus = getBMIStatus(bmi);
    
    // Calculate Daily Caloric Needs (using Harris-Benedict Formula)
    const bmr = calculateBMR(userData.gender, userData.weight, userData.height, userData.age);
    const tdee = calculateTDEE(bmr, userData.activityLevel);
    
    // Adjust calories based on goal
    const calorieIntake = adjustCaloriesForGoal(tdee, userData.fitnessGoal);
    
    // Calculate macronutrients
    const macros = calculateMacronutrients(calorieIntake, userData.fitnessGoal, userData.weight);
    
    // Get diet plan
    const dietPlan = generateDietPlan(userData, macros);
    
    // Get workout plan
    const workoutPlan = generateWorkoutPlan(userData);
    
    // Calculate progress timeline
    const timeline = calculateProgressTimeline(userData);
    
    return {
        bmi,
        bmiStatus,
        bmr: Math.round(bmr),
        tdee: Math.round(tdee),
        recommendedCalories: Math.round(calorieIntake),
        macros,
        dietPlan,
        workoutPlan,
        timeline,
        progress: calculateProgressMetrics(userData)
    };
}

// BMI Calculation
function calculateBMI(height, weight) {
    const heightInMeters = height / 100;
    return (weight / (heightInMeters * heightInMeters)).toFixed(1);
}

// Get BMI Status
function getBMIStatus(bmi) {
    if (bmi < 18.5) return "Underweight";
    if (bmi < 25) return "Normal Weight";
    if (bmi < 30) return "Overweight";
    return "Obese";
}

// BMR Calculation (Harris-Benedict Revised)
function calculateBMR(gender, weight, height, age) {
    if (gender === 'male') {
        return 88.362 + (13.397 * weight) + (4.799 * height) - (5.677 * age);
    } else {
        return 447.593 + (9.247 * weight) + (3.098 * height) - (4.330 * age);
    }
}

// TDEE Calculation based on activity level
function calculateTDEE(bmr, activityLevel) {
    const multipliers = {
        'sedentary': 1.2,
        'light': 1.375,
        'moderate': 1.55,
        'intense': 1.725,
        'veryIntense': 1.9
    };
    return bmr * (multipliers[activityLevel] || 1.5);
}

// Adjust calories for fitness goal
function adjustCaloriesForGoal(tdee, goal) {
    switch(goal) {
        case 'weightLoss':
            return tdee - 500; // 500 calorie deficit = ~0.5 kg/week loss
        case 'muscleGain':
            return tdee + 300; // 300 calorie surplus = muscle growth
        case 'endurance':
            return tdee; // Maintenance with focus on cardio
        case 'maintenance':
        default:
            return tdee;
    }
}

// Calculate macronutrients
function calculateMacronutrients(calories, goal, weight) {
    let protein, carbs, fat;
    
    // Protein: Higher for muscle gain, weight loss
    if (goal === 'muscleGain' || goal === 'weightLoss') {
        protein = weight * 2.2; // 2.2g per kg
    } else {
        protein = weight * 1.6; // 1.6g per kg
    }
    
    // Fat: 25% of calories
    fat = (calories * 0.25) / 9;
    
    // Carbs: Remaining calories
    carbs = (calories - (protein * 4) - (fat * 9)) / 4;
    
    return {
        protein: Math.round(protein),
        carbs: Math.round(carbs),
        fat: Math.round(fat)
    };
}

// Generate personalized diet plan
function generateDietPlan(userData, macros) {
    const { fitnessGoal, dietaryPreference, mealsPerDay, allergies } = userData;
    const foodOptions = getDietFoodOptions(dietaryPreference, allergies);
    
    let dietItems = [];
    
    // Base recommendations
    if (fitnessGoal === 'weightLoss') {
        dietItems.push(`Eat ${foodOptions.proteins.join(', ')} for lean protein`);
        dietItems.push(`Include ${foodOptions.vegetables}`);
        dietItems.push("Avoid sugary drinks and processed foods");
        dietItems.push("Drink 2.5-3 liters of water daily");
    } else if (fitnessGoal === 'muscleGain') {
        dietItems.push(`High protein intake: ${macros.protein}g daily`);
        dietItems.push(`Include ${foodOptions.proteins.join(', ')}`);
        dietItems.push(`Complex carbs: ${foodOptions.carbs}`);
        dietItems.push("Eat calorie surplus meals");
    } else if (fitnessGoal === 'endurance') {
        dietItems.push("Focus on complex carbohydrates for energy");
        dietItems.push(`Include ${foodOptions.carbs}`);
        dietItems.push("Timing: Carbs 2-3 hours before workout");
        dietItems.push("Post-workout: Protein + carbs within 30 mins");
    } else {
        dietItems.push(`Balanced diet: Protein ${macros.protein}g, Carbs ${macros.carbs}g, Fat ${macros.fat}g`);
        dietItems.push(`Include ${foodOptions.proteins.join(', ')}`);
        dietItems.push(`Add ${foodOptions.vegetables}`);
        dietItems.push("Maintain consistent meal timing");
    }
    
    // Meals per day breakdown
    if (mealsPerDay >= 3) {
        dietItems.push(`Spread into ${mealsPerDay} balanced meals throughout the day`);
    }
    
    // Allergies note
    if (userData.allergies) {
        dietItems.push(`⚠️ Avoid: ${userData.allergies}`);
    }
    
    return dietItems;
}

// Generate personalized workout plan
function generateWorkoutPlan(userData) {
    const { fitnessGoal, workoutType, activityLevel, age } = userData;
    let workoutItems = [];
    
    let frequency = 3;
    if (activityLevel === 'sedentary' || activityLevel === 'light') {
        frequency = 3; // Start with 3 days
    } else if (activityLevel === 'moderate') {
        frequency = 4;
    } else {
        frequency = 5;
    }
    
    if (fitnessGoal === 'weightLoss') {
        workoutItems.push(`${frequency} days per week of mixed cardio & strength`);
        workoutItems.push("20-30 mins cardio (running, cycling, swimming)");
        workoutItems.push("20 mins resistance training (weights or bodyweight)");
        workoutItems.push("HIIT sessions 2x per week for fat burning");
        workoutItems.push("Active rest days: Walking, stretching, yoga");
    } else if (fitnessGoal === 'muscleGain') {
        workoutItems.push("5-6 days/week strength training split:");
        workoutItems.push("• Day 1: Chest & Triceps");
        workoutItems.push("• Day 2: Back & Biceps");
        workoutItems.push("• Day 3: Legs");
        workoutItems.push("• Day 4: Shoulders & Abs");
        workoutItems.push("10-12 reps, 3-4 sets per exercise");
        workoutItems.push("Rest 48 hours between muscle groups");
    } else if (fitnessGoal === 'endurance') {
        workoutItems.push("4-5 days per week endurance training:");
        workoutItems.push("Long-distance running/cycling 2x weekly");
        workoutItems.push("Tempo workouts (sustained effort)");
        workoutItems.push("Interval training 1-2x weekly");
        workoutItems.push("Flexibility & strength 2x weekly (prevent injury)");
    } else {
        frequency = Math.min(frequency, 4);
        workoutItems.push(`${frequency} days per week of varied exercise`);
        workoutItems.push("30 mins cardio (walking, jogging, cycling)");
        workoutItems.push("Strength training 2-3x weekly (6-8 exercises)");
        workoutItems.push("Flexibility work: Yoga or stretching daily");
    }
    
    // Warm-up and cool-down
    workoutItems.push("Always: 5 mins warm-up + 5 mins cool-down");
    workoutItems.push("Rest 1-2 days per week for recovery");
    
    return workoutItems;
}

// Get food options based on dietary preference
function getDietFoodOptions(preference, allergies) {
    const options = {
        omnivore: {
            proteins: ['Chicken', 'Fish', 'Eggs', 'Beef', 'Turkey'],
            vegetables: 'broccoli, spinach, carrots, bell peppers, green beans',
            carbs: 'brown rice, oats, sweet potato, whole wheat bread, quinoa',
            dairy: 'Greek yogurt, milk, cheese'
        },
        vegetarian: {
            proteins: ['Paneer', 'Yogurt', 'Lentils', 'Chickpeas', 'Tofu'],
            vegetables: 'broccoli, spinach, carrots, bell peppers, green beans',
            carbs: 'brown rice, oats, sweet potato, whole wheat bread, quinoa',
            dairy: 'Greek yogurt, milk, cheese'
        },
        vegan: {
            proteins: ['Lentils', 'Chickpeas', 'Tofu', 'Tempeh', 'Hemp seeds'],
            vegetables: 'broccoli, spinach, carrots, bell peppers, green beans',
            carbs: 'brown rice, oats, sweet potato, whole wheat bread, quinoa',
            dairy: 'Almond milk, soy milk, nutritional yeast'
        },
        keto: {
            proteins: ['Chicken', 'Fish', 'Beef', 'Eggs'],
            vegetables: 'leafy greens, zucchini, avocado, cauliflower',
            carbs: 'Minimal carbs, focus on healthy fats',
            dairy: 'Full-fat yogurt, cheese, butter'
        },
        halal: {
            proteins: ['Halal Chicken', 'Halal Beef', 'Fish', 'Eggs'],
            vegetables: 'broccoli, spinach, carrots, bell peppers, green beans',
            carbs: 'brown rice, oats, sweet potato, whole wheat bread, quinoa',
            dairy: 'Halal milk, yogurt, cheese'
        }
    };
    
    return options[preference] || options.omnivore;
}

// Calculate progress timeline
function calculateProgressTimeline(userData) {
    const { weight, targetWeight, fitnessGoal } = userData;
    const weightDiff = Math.abs(weight - targetWeight);
    
    if (fitnessGoal === 'weightLoss') {
        const weeksNeeded = Math.ceil(weightDiff / (0.5)); // 0.5 kg per week is healthy
        return `Expected to reach target in ${weeksNeeded} weeks (~${Math.ceil(weeksNeeded / 4)} months) (Assuming 0.5 kg/week loss)`;
    } else if (fitnessGoal === 'muscleGain') {
        const weeksNeeded = Math.ceil(weightDiff / 0.25) * 2; // Slower, more muscle-focused
        return `Building muscle takes 8-12 weeks for visible results. Target goal: ${weeksNeeded}+ weeks with consistent training`;
    } else {
        return "Results visible in 4-6 weeks with consistent effort";
    }
}

// Calculate progress metrics
function calculateProgressMetrics(userData) {
    return {
        startDate: new Date().toLocaleDateString(),
        weeklyCheckup: "Every Sunday - weigh yourself and measure progress",
        tracking: "Take progress photos every 2 weeks",
        adjustments: "Reassess plan every 4 weeks"
    };
}

// ============================================
// BACKEND INTEGRATION (Ready for Flask/FastAPI)
// ============================================
async function sendToBackend(userData, localRecommendations) {
    try {
        // Configure your backend URL here
        const BACKEND_URL = "http://localhost:5000/api/recommend"; // Flask
        // OR use: "http://localhost:8000/api/recommend"; // FastAPI
        
        const response = await fetch(BACKEND_URL, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                user_data: userData,
                local_recommendations: localRecommendations
            })
        });
        
        if (response.ok) {
            const backendData = await response.json();
            console.log("Backend response:", backendData);
            return backendData.recommendations || localRecommendations;
        } else {
            throw new Error("Backend returned error");
        }
    } catch (error) {
        console.warn("Backend unavailable, proceeding with local calculations");
        throw error;
    }
}

// ============================================
// DISPLAY RESULTS
// ============================================
function displayResults(userData, recommendations) {
    const { name, age, weight, targetWeight } = userData;
    
    let html = `
        <div class="result-header">
            <h2>Hello, ${name}! 👋</h2>
            <p>Your personalized health transformation plan is ready</p>
        </div>
        
        <!-- BMI Section -->
        <div class="bmi-box">
            <div class="label">YOUR BMI</div>
            <div class="value">${recommendations.bmi}</div>
            <div class="status">${recommendations.bmiStatus}</div>
        </div>
        
        <!-- Key Metrics -->
        <div class="stats-grid">
            <div class="stat-card">
                <div class="label">Daily Caloric Needs</div>
                <div class="value">${recommendations.tdee} cal</div>
            </div>
            <div class="stat-card">
                <div class="label">Recommended Intake</div>
                <div class="value">${recommendations.recommendedCalories} cal</div>
            </div>
            <div class="stat-card">
                <div class="label">Weight Goal</div>
                <div class="value">${targetWeight} kg</div>
            </div>
            <div class="stat-card">
                <div class="label">Expected Weeks</div>
                <div class="value">${recommendations.timeline.split(' ')[4]}</div>
            </div>
        </div>
        
        <!-- Macronutrients -->
        <div class="calories">
            <div class="label">Daily Macronutrient Distribution</div>
            <div style="margin-top: 10px; font-size: 14px;">
                <div>Protein: <strong>${recommendations.macros.protein}g</strong></div>
                <div>Carbs: <strong>${recommendations.macros.carbs}g</strong></div>
                <div>Fat: <strong>${recommendations.macros.fat}g</strong></div>
            </div>
        </div>
        
        <!-- Diet Plan -->
        <div class="section-header">🍎 Personalized Diet Plan</div>
        <div class="diet-plan">
            <ul class="diet-items">
                ${recommendations.dietPlan.map(item => `<li>${item}</li>`).join('')}
            </ul>
        </div>
        
        <!-- Workout Plan -->
        <div class="section-header">💪 Personalized Workout Plan</div>
        <div class="workout-plan">
            <ul class="workout-items">
                ${recommendations.workoutPlan.map(item => `<li>${item}</li>`).join('')}
            </ul>
        </div>
        
        <!-- Progress Timeline -->
        <div class="section-header">📈 Expected Progress</div>
        <div class="note">
            <strong>Timeline:</strong> ${recommendations.timeline}
        </div>
        
        <!-- Tracking Reminders -->
        <div class="section-header">📋 Progress Tracking</div>
        <div class="note">
            <strong>🗓️ Weekly Check-in:</strong> ${recommendations.progress.weeklyCheckup}<br>
            <strong>📸 Photo Tracking:</strong> ${recommendations.progress.tracking}<br>
            <strong>🔄 Plan Review:</strong> ${recommendations.progress.adjustments}
        </div>
        
        <!-- Medical Disclaimer -->
        <div class="note" style="margin-top: 20px; background: #e7f3ff; border-color: #2196F3; color: #0c3a66;">
            <strong>⚠️ Important:</strong> This is an AI-generated recommendation based on general health principles. 
            Please consult with a healthcare professional, dietitian, or fitness trainer before starting any new diet or exercise program, 
            especially if you have pre-existing medical conditions.
        </div>
    `;
    
    resultDiv.innerHTML = html;
}

function showError(message) {
    resultSection.style.display = 'block';
    resultDiv.innerHTML = `<div class="error">⚠️ ${message}</div>`;
}