from flask import Flask, render_template, request, redirect, url_for, session, flash

app = Flask(__name__)
app.secret_key = "supersecretkey"  # Needed for sessions

# Simulated user storage (in-memory dictionary)
users = {}  # format: {email: {"firstname":..., "surname":..., "phone":..., "password":...}}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        firstname = request.form["firstname"]
        surname = request.form["surname"]
        email = request.form["email"]
        phone = request.form["phone"]
        password = request.form["password"]

        if email in users:
            flash("Email already registered!")
            return redirect(url_for("signup"))

        users[email] = {
            "firstname": firstname,
            "surname": surname,
            "phone": phone,
            "password": password
        }

        flash("Account created successfully! Please login.")
        return redirect(url_for("login"))

    return render_template("signup.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        if email in users and users[email]["password"] == password:
            session["user"] = email
            return redirect(url_for("dashboard"))
        else:
            flash("Invalid email or password!")
            return redirect(url_for("login"))

    return render_template("login.html")

@app.route("/dashboard", methods=["GET", "POST"])
def dashboard():
    if "user" not in session:
        return redirect(url_for("login"))

    bmi_result = None
    recommendation = None
    bmi_category = None

    if request.method == "POST":
        weight = float(request.form["weight"])
        height_cm = float(request.form["height"])
        height_m = height_cm / 100
        bmi_result = round(weight / (height_m ** 2), 2)

        # Determine BMI category and exercise recommendation
        if bmi_result < 18.5:
            bmi_category = "Underweight"
            recommendation = [
                "Strength training 2-3 times per week",
                "High-calorie, nutrient-dense diet",
                "Moderate cardio 1-2 times per week"
            ]
        elif 18.5 <= bmi_result < 24.9:
            bmi_category = "Normal weight"
            recommendation = [
                "Maintain regular cardio exercises",
                "Strength training 2-3 times per week",
                "Balanced diet with adequate protein"
            ]
        elif 25 <= bmi_result < 29.9:
            bmi_category = "Overweight"
            recommendation = [
                "Cardio 4-5 times per week",
                "Strength training 2-3 times per week",
                "Reduce calorie intake, focus on whole foods"
            ]
        else:
            bmi_category = "Obese"
            recommendation = [
                "Daily cardio, start with walking",
                "Light strength training",
                "Consult a dietitian for weight loss plan"
            ]

    return render_template("dashboard.html", bmi=bmi_result, bmi_category=bmi_category,
                           recommendation=recommendation, user=users[session["user"]])

@app.route("/profile")
def profile():
    if "user" not in session:
        return redirect(url_for("login"))
    return render_template("profile.html", user=users[session["user"]])

@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("home"))

@app.route("/support")
def support():
    if "user" not in session:
        return redirect(url_for("login"))
    return "<h2>Support Page - Coming Soon</h2>"

@app.route("/donate")
def donate():
    if "user" not in session:
        return redirect(url_for("login"))
    return "<h2>Donation Page - Coming Soon</h2>"

if __name__ == "__main__":
    app.run(debug=True)