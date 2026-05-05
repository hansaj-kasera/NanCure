from flask import Flask, render_template, request
from logic.tdee import calculate_bmr, get_activity_multiplier
from logic.diet import generate_diet

app = Flask(__name__)


# 🔹 Home Page
@app.route('/')
def home():
    return render_template("index.html")


@app.route('/about')
def about():
    return render_template("about.html")


# 🔹 Calculate + Redirect to Dashboard
@app.route('/calculate')
def calculate():
    data = request.args

    # Inputs
    age = int(data['age'])
    weight = float(data['weight'])
    height = float(data['height'])
    gender = data['gender']
    activity = data['activity']
    goal = data['goal']
    diet_type = data.get('diet', 'veg')

    # 🔹 BMR & TDEE
    bmr = calculate_bmr(weight, height, age, gender)
    tdee = bmr * get_activity_multiplier(activity)

    # 🔹 Goal Calories
    if goal == "fat_loss":
        calories = tdee - 500
    elif goal == "muscle_gain":
        calories = tdee + 300
    else:
        calories = tdee

    # 🔥 Insight message (FIXED POSITION)
    if goal == "fat_loss":
        insight = "You are in a calorie deficit. Stay consistent to lose fat."
    elif goal == "muscle_gain":
        insight = "You are in a calorie surplus. Combine with strength training."
    else:
        insight = "Balanced calories to maintain your current physique."

    # 🔥 Timeline Logic
    if goal == "fat_loss":
        weeks = (weight * 0.15) / 0.5
    elif goal == "muscle_gain":
        weeks = (weight * 0.15) / 0.25
    else:
        weeks = 0

    # 🔹 Macros
    protein = weight * 2
    fats = (calories * 0.25) / 9
    carbs = (calories - (protein * 4 + fats * 9)) / 4

    # 🔹 Diet Plan
    diet = generate_diet(calories, weight, diet_type)

    # 🔹 Render Dashboard
    return render_template(
        "dashboard.html",
        calories=round(calories),
        protein=round(protein),
        carbs=round(carbs),
        fats=round(fats),
        diet=diet,
        weeks=round(weeks),
        goal=goal,
        insight=insight
    )


# 🔹 Run App
if __name__ == "__main__":
    app.run(debug=True)