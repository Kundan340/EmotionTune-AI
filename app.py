

from functools import wraps
from flask import (
    Flask, render_template, request, jsonify,
    redirect, url_for, session, flash
)
from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)

from emotion import detect_emotion
from recommendation import recommend_music

import os
import tempfile
import sqlite3


app = Flask(__name__)

# Development secret key
app.secret_key = os.environ.get(
    "SECRET_KEY",
    "change-this-development-secret-key"
)

DATABASE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "users.db"
)


# --------------------------------
# DATABASE SETUP
# --------------------------------

def get_db_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def create_users_table():
    connection = get_db_connection()

    try:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                email TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL
            )
        """)

        connection.commit()

    finally:
        connection.close()


create_users_table()


# --------------------------------
# LOGIN REQUIRED DECORATOR
# --------------------------------

def login_required(route_function):

    @wraps(route_function)
    def wrapper(*args, **kwargs):

        if "user_id" not in session:
            return redirect(url_for("login"))

        return route_function(*args, **kwargs)

    return wrapper


# --------------------------------
# HOME PAGE
# --------------------------------

@app.route("/")
@login_required
def home():
    return render_template("index.html")


# --------------------------------
# REGISTRATION
# --------------------------------

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        email = request.form.get(
            "email", ""
        ).strip().lower()

        password = request.form.get(
            "password", ""
        )

        confirm_password = request.form.get(
            "confirm_password", ""
        )

        if not email or not password:
            flash("Please enter email and password.")
            return redirect(url_for("register"))

        if password != confirm_password:
            flash("Passwords do not match.")
            return redirect(url_for("register"))

        if len(password) < 8:
            flash("Password must contain at least 8 characters.")
            return redirect(url_for("register"))

        hashed_password = generate_password_hash(password)

        connection = get_db_connection()

        try:
            connection.execute(
                """
                INSERT INTO users (email, password)
                VALUES (?, ?)
                """,
                (email, hashed_password)
            )

            connection.commit()

            flash("Registration successful! Please log in.")
            return redirect(url_for("login"))

        except sqlite3.IntegrityError:
            flash("This email is already registered.")
            return redirect(url_for("register"))

        finally:
            connection.close()

    return render_template("register.html")


# --------------------------------
# LOGIN
# --------------------------------

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get(
            "email", ""
        ).strip().lower()

        password = request.form.get(
            "password", ""
        )

        connection = get_db_connection()

        try:
            user = connection.execute(
                "SELECT * FROM users WHERE email = ?",
                (email,)
            ).fetchone()

        finally:
            connection.close()

        if user and check_password_hash(
            user["password"], password
        ):

            session.clear()

            session["user_id"] = user["id"]
            session["user_email"] = user["email"]

            flash("Login successful!")

            return redirect(url_for("home"))

        flash("Invalid email or password.")
        return redirect(url_for("login"))

    return render_template("login.html")


# --------------------------------
# LOGOUT
# --------------------------------

@app.route("/logout")
def logout():

    session.clear()

    flash("You have been logged out.")

    return redirect(url_for("login"))


# --------------------------------
# EMOTION DETECTION API
# --------------------------------

@app.route("/detect-emotion", methods=["POST"])
@login_required
def detect_emotion_api():

    if "image" not in request.files:
        return jsonify({
            "success": False,
            "error": "No image received."
        }), 400

    image = request.files["image"]

    if image.filename == "":
        return jsonify({
            "success": False,
            "error": "No image selected."
        }), 400

    image_path = None

    try:
        with tempfile.NamedTemporaryFile(
            suffix=".jpg",
            delete=False
        ) as temp_file:

            image_path = temp_file.name

        image.save(image_path)

        detected_emotion = detect_emotion(image_path)

        return jsonify({
            "success": True,
            "emotion": detected_emotion
        })

    except Exception as error:

        print("Emotion Detection Error:", str(error))

        return jsonify({
            "success": False,
            "error": "Could not detect emotion. Please try again."
        }), 500

    finally:

        if image_path and os.path.exists(image_path):
            os.remove(image_path)


# --------------------------------
# MUSIC RECOMMENDATION API
# --------------------------------

@app.route("/recommend-music", methods=["POST"])
@login_required
def recommend_music_api():

    data = request.get_json(silent=True)

    if not data or not isinstance(data, dict):
        return jsonify({
            "success": False,
            "error": "Invalid request data."
        }), 400

    emotion = data.get("emotion")

    if not isinstance(emotion, str) or not emotion.strip():
        return jsonify({
            "success": False,
            "error": "Emotion is required."
        }), 400

    detected_emotion = emotion.strip().lower()

    try:
        recommendation = recommend_music(detected_emotion)

        return jsonify({
            "success": True,
            "recommendation": recommendation
        })

    except Exception as error:

        print("Music Recommendation Error:", str(error))

        return jsonify({
            "success": False,
            "error": "Could not generate music recommendations."
        }), 500


# --------------------------------
# RUN FLASK APPLICATION
# --------------------------------python app.py

if __name__ == "__main__":
    app.run(debug=True)
