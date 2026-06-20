from flask import Flask, render_template, request, redirect, session
import sqlite3
import os
import matplotlib.pyplot as plt

import database

from pdf_reader import extract_pdf_text

from nlp_analyzer import (
    simplify_terms,
    calculate_health_score,
    get_risk_level,
    generate_summary
)

from disease_predictor import predict_diseases
from ml_predictor import predict_health_risk
import re
from health_chatbot import get_health_response
from health_chatbot import get_health_response
from pdf_generator import create_report_pdf
from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)
app = Flask(__name__)

app.secret_key = "health_companion_secret"

UPLOAD_FOLDER = "uploads"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

if not os.path.exists("static/charts"):
    os.makedirs("static/charts")


@app.route("/")
def home():
    return render_template("landing.html")


# ---------------- REGISTER ---------------- #

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        password= request.form["password"]
        hashed_password=generate_password_hash(password)

        conn = sqlite3.connect("health.db")
        cursor = conn.cursor()

        try:

            cursor.execute(
                """
                INSERT INTO users(name,email,password)
                VALUES(?,?,?)
                """,
                (name, email, hashed_password)
            )

            conn.commit()

            return redirect("/login")

        except:
            return "Email already exists"

        finally:
            conn.close()

    return render_template("register.html")


# ---------------- LOGIN ---------------- #

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        conn = sqlite3.connect("health.db")
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT * FROM users
            WHERE email=? 
            """,
            (email,)
        )

        user = cursor.fetchone()

        conn.close()

        if user and check_password_hash(
            user[3],
            password
        ):


            session["user"] = user[1]

            return redirect("/dashboard")

        return "Invalid Login"

    return render_template("login.html")


# ---------------- DASHBOARD ---------------- #

@app.route("/dashboard")
def dashboard():

    if "user" not in session:
        return redirect("/login")

    return render_template(
        "dashboard.html",
        username=session["user"]
    )


# ---------------- HISTORY ---------------- #

@app.route("/history")
def history():

    if "user" not in session:
        return redirect("/login")

    conn = sqlite3.connect("health.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT report_name,
               health_score,
               risk_level
        FROM reports
        WHERE username=?
        """,
        (session["user"],)
    )

    reports = cursor.fetchall()

    conn.close()

    return render_template(
        "history.html",
        reports=reports
    )


# ---------------- ANALYTICS ---------------- #

@app.route("/analytics")
def analytics():

    if "user" not in session:
        return redirect("/login")

    conn = sqlite3.connect("health.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT health_score, risk_level
        FROM reports
        WHERE username=?
        """,
        (session["user"],)
    )

    data = cursor.fetchall()

    conn.close()

    total_reports = len(data)

    scores = []
    average_score = 0

    low_count = 0
    medium_count = 0
    high_count = 0

    if total_reports > 0:

        scores = [row[0] for row in data]

        average_score = round(
            sum(scores) / total_reports,
            2
        )

        low_count = len(
            [row for row in data if row[1] == "Low"]
        )

        medium_count = len(
            [row for row in data if row[1] == "Medium"]
        )

        high_count = len(
            [row for row in data if row[1] == "High"]
        )

        plt.figure(figsize=(6, 4))

        plt.plot(
            range(1, len(scores) + 1),
            scores,
            marker="o"
        )

        plt.title("Health Score Trend")
        plt.xlabel("Report Number")
        plt.ylabel("Health Score")
        plt.grid(True)

        plt.savefig(
            "static/charts/health_score.png"
        )

        plt.close()

    return render_template(
        "analytics.html",
        total_reports=total_reports,
        average_score=average_score,
        low_count=low_count,
        medium_count=medium_count,
        high_count=high_count
    )


# ---------------- PDF UPLOAD ---------------- #

@app.route("/upload", methods=["POST"])
def upload_report():

    if "user" not in session:
        return redirect("/login")

    uploaded_file = request.files["report"]

    if uploaded_file.filename == "":
        return "No file selected"

    if not uploaded_file.filename.lower().endswith(".pdf"):
        return "Please upload PDF files only."

    file_path = os.path.join(
        app.config["UPLOAD_FOLDER"],
        uploaded_file.filename
    )

    uploaded_file.save(file_path)

    extracted_text = extract_pdf_text(file_path)
    session["latest_report"] = extracted_text
    medical_terms_found = simplify_terms(
        extracted_text
    )

    health_score = calculate_health_score(
        extracted_text
    )

    risk_level = get_risk_level(
        health_score
    )

    english_summary, telugu_summary = generate_summary(
        extracted_text
    )

    predictions, recommendations = predict_diseases(
        extracted_text
    )
    ml_risk = "Not Available"

    try:

        sugar_match = re.search(
            r'Blood Sugar.*?(\d+)',
            extracted_text,
            re.IGNORECASE
        )

        bp_match = re.search(
            r'Blood Pressure.*?(\d+)/(\d+)',
            extracted_text,
            re.IGNORECASE
        )

        hb_match = re.search(
            r'Hemoglobin.*?(\d+\.?\d*)',
            extracted_text,
            re.IGNORECASE
        )

        if sugar_match and bp_match and hb_match:

            sugar = int(
                sugar_match.group(1)
            )

            bp = int(
                bp_match.group(1)
            )

            hemoglobin = float(
                hb_match.group(1)
            )

            ml_risk = predict_health_risk(
                sugar,
                bp,
                hemoglobin
            )

    except Exception:
        pass
   

    conn = sqlite3.connect("health.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO reports
        (
            username,
            report_name,
            health_score,
            risk_level
        )
        VALUES(?,?,?,?)
        """,
        (
            session["user"],
            uploaded_file.filename,
            health_score,
            risk_level
        )
    )

    conn.commit()
    conn.close()

    session["health_score"] = health_score

    session["risk_level"] = risk_level

    session["english_summary"] = english_summary

    session["predictions"] = predictions

    session["recommendations"] = recommendations
    return render_template(
    "report.html",
    extracted_text=extracted_text,
    medical_terms=medical_terms_found,
    health_score=health_score,
    risk_level=risk_level,
    english_summary=english_summary,
    telugu_summary=telugu_summary,
    predictions=predictions,
    recommendations=recommendations,
    ml_risk=ml_risk
)
@app.route("/chatbot", methods=["GET", "POST"])
def chatbot():

    if "user" not in session:
        return redirect("/login")

    answer = ""

    if request.method == "POST":

        question = request.form["question"]

        report_text = session.get(
                "latest_report",
                 ""
        )

        answer = get_health_response(
    question,
    report_text
)

    return render_template(
        "chatbot.html",
        answer=answer
    )
@app.route("/download_report")
def download_report():

    pdf_path = "static/ai_health_report.pdf"

    create_report_pdf(
        pdf_path,
        session.get("health_score"),
        session.get("risk_level"),
        session.get("english_summary"),
        session.get("predictions"),
        session.get("recommendations")
    )

    return redirect("/static/ai_health_report.pdf")
# ---------------- LOGOUT ---------------- #

@app.route("/logout")
def logout():

    session.pop("user", None)

    return redirect("/login")


if __name__ == "__main__":
    app.run(debug=True)