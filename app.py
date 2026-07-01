from config import Config
from ai.gemini_service import analyze_resume
from ai.resume_analyzer import parse_resume
from utils.resume_parser import extract_text
import os
from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from flask_login import (
    LoginManager,
    UserMixin,
    login_user,
    login_required,
    logout_user,
    current_user,
)

from config import Config

# =========================
# Create Required Folders
# =========================
os.makedirs("database", exist_ok=True)
os.makedirs("uploads", exist_ok=True)
os.makedirs("reports", exist_ok=True)

# =========================
# Flask App
# =========================
app = Flask(__name__)
app.config.from_object(Config)

db = SQLAlchemy(app)

login_manager = LoginManager(app)
login_manager.login_view = "login"


# =========================
# Database Model
# =========================
class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(100), nullable=False)


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


# =========================
# Home
# =========================
@app.route("/")
def home():
    return render_template("index.html")


# =========================
# Register
# =========================
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form.get("username")
        password = request.form.get("password")

        existing_user = User.query.filter_by(username=username).first()

        if existing_user:
            flash("User already exists! Please Login.")
            return redirect(url_for("login"))

        new_user = User(
            username=username,
            password=password
        )

        db.session.add(new_user)
        db.session.commit()

        flash("Registration Successful!")
        return redirect(url_for("login"))

    return render_template("register.html")


# =========================
# Login
# =========================
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form.get("username")
        password = request.form.get("password")

        user = User.query.filter_by(username=username).first()

        if user and user.password == password:
            login_user(user)
            flash("Login Successful")
            return redirect(url_for("dashboard"))

        flash("Invalid Username or Password")

    return render_template("login.html")


# =========================
# Dashboard
# =========================
@app.route("/dashboard")
@login_required
def dashboard():
    return render_template(
        "dashboard.html",
        name=current_user.username
    )


# =========================
# Upload Resume
# =========================
@app.route("/upload", methods=["GET", "POST"])
@login_required
def upload():

    if request.method == "POST":

        file = request.files.get("resume")

        if file and file.filename != "":

            path = os.path.join(
                app.config["UPLOAD_FOLDER"],
                file.filename
            )

            file.save(path)

            flash("Resume Uploaded Successfully!")

            return redirect(url_for("dashboard"))

        flash("Please select a file.")

    return render_template("upload.html")


# =========================
# Analyze Resume
# =========================
@app.route("/analyze", methods=["POST"])
@login_required
def analyze():

    print("========== ANALYZE START ==========")

    if "resume" not in request.files:
        flash("Please choose a resume.")
        return redirect(url_for("upload"))

    file = request.files["resume"]

    if file.filename == "":
        flash("Please choose a resume.")
        return redirect(url_for("upload"))

    print("Resume:", file.filename)

    # Extract resume text
    resume_text = extract_text(file)

    print("=" * 60)
    print(resume_text)
    print("=" * 60)

    print("Characters extracted:", len(resume_text))

    if not resume_text.strip():
        flash("Unable to read this resume.")
        return redirect(url_for("upload"))

    print("Calling Gemini AI...")

    # Analyze with Gemini
    result = analyze_resume(resume_text)

    print("Gemini Result:")
    print(result)

    return render_template(
        "result.html",
        result=result
    )
# Logout
# =========================
@app.route("/logout")
@login_required
def logout():

    logout_user()

    flash("Logged out successfully.")

    return redirect(url_for("login"))


# =========================
# Run
# =========================
if __name__ == "__main__":

    with app.app_context():
        db.create_all()

    app.run(debug=True)