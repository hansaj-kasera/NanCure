from flask import Flask, render_template, request, redirect, session
import sqlite3
from datetime import date

from ai_parser import parse_food
from logic.tdee import calculate_bmr, get_activity_multiplier
from logic.diet import generate_diet

app = Flask(__name__)
app.secret_key = "nancure_secret_key"


# 🔹 DATABASE HELPER
def get_db():
    return sqlite3.connect("users.db")


# 🔹 HOME
@app.route('/')
def home():
    if 'user' not in session:
        return redirect('/login')
    return render_template("index.html")


# 🔹 ABOUT
@app.route('/about')
def about():
    return render_template("about.html")


# 🔹 SIGNUP
@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        conn = get_db()
        cursor = conn.cursor()

        try:
            cursor.execute(
                "INSERT INTO users (username, password) VALUES (?, ?)",
                (username, password)
            )
            conn.commit()
            return redirect('/login')
        except:
            return "Username already exists"

    return render_template("signup.html")


# 🔹 LOGIN
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        conn = get_db()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE username=? AND password=?",
            (username, password)
        )

        user = cursor.fetchone()

        if user:
            session['user'] = username
            return redirect('/')
        else:
            return "Invalid credentials"

    return render_template("login.html")


# 🔹 LOGOUT
@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect('/login')


# 🔥 ADD LOG (FIXED)
@app.route('/add-log', methods=['POST'])
def add_log():
    if 'user' not in session:
        return redirect('/login')

    user_input = request.form['food']
    username = session['user']
    today = str(date.today())

    parsed_items = parse_food(user_input)
    print("AI OUTPUT:", parsed_items)

    conn = get_db()
    cursor = conn.cursor()

    for item in parsed_items:
        cursor.execute(
            "INSERT INTO logs (username, food, quantity, date) VALUES (?, ?, ?, ?)",
            (username, item["food"], item["quantity"], today)
        )

    conn.commit()
    conn.close()

    # 🔥 FIX: redirect back to calculate (dashboard)
    return redirect('/calculate')

# 🔥 DELETE SINGLE LOG
@app.route('/delete-log/<int:log_id>', methods=['POST'])
def delete_log(log_id):

    if 'user' not in session:
        return redirect('/login')

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM logs WHERE id=?",
        (log_id,)
    )

    conn.commit()
    conn.close()

    return redirect(request.referrer)



# 🔥 CLEAR ALL TODAY LOGS
@app.route('/clear-logs', methods=['POST'])
def clear_logs():

    if 'user' not in session:
        return redirect('/login')

    today = str(date.today())
    username = session['user']

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM logs WHERE username=? AND date=?",
        (username, today)
    )

    conn.commit()
    conn.close()

    return redirect(request.referrer)

# 🔹 CALCULATE
@app.route('/calculate')
def calculate():
    if 'user' not in session:
        return redirect('/login')

    # 🔥 HANDLE DATA (IMPORTANT FIX)
    if request.args:
        session['last_data'] = request.args
        data = request.args
    else:
        data = session.get('last_data')

        if not data:
            return redirect('/')

    # 🔹 INPUTS
    age = int(data['age'])
    weight = float(data['weight'])
    height = float(data['height'])
    gender = data['gender']
    activity = data['activity']
    goal = data['goal']
    diet_type = data.get('diet', 'veg')

    # 🔹 CALCULATIONS
    bmr = calculate_bmr(weight, height, age, gender)
    tdee = bmr * get_activity_multiplier(activity)

    if goal == "fat_loss":
        calories = tdee - 500
        insight = "You are in a calorie deficit. Stay consistent."
        weeks = (weight * 0.15) / 0.5
    elif goal == "muscle_gain":
        calories = tdee + 300
        insight = "You are in a calorie surplus. Train hard."
        weeks = (weight * 0.15) / 0.25
    else:
        calories = tdee
        insight = "Maintain your current physique."
        weeks = 0

    protein = weight * 2
    fats = (calories * 0.25) / 9
    carbs = (calories - (protein * 4 + fats * 9)) / 4

    diet = generate_diet(calories, weight, diet_type)

    # 🔥 FETCH LOGS
    from datetime import date
    today = str(date.today())
    username = session['user']

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute(
    "SELECT id, food, quantity FROM logs WHERE username=? AND date=?",
    (username, today)
)

    logs = cursor.fetchall()
    conn.close()

    logs = [
    {
        "id": l[0],
        "food": l[1],
        "quantity": l[2]
    }
    for l in logs
]

    return render_template(
        "dashboard.html",
        calories=round(calories),
        protein=round(protein),
        carbs=round(carbs),
        fats=round(fats),
        diet=diet,
        weeks=round(weeks),
        goal=goal,
        insight=insight,
        logs=logs
    )


@app.route('/detailed-diet')
def detailed_diet():

    if 'user' not in session:
        return redirect('/login')

    return render_template("detailed_diet.html")

# 🔹 RUN
if __name__ == "__main__":
    app.run(debug=True)