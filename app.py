
import os
import sqlite3

from flask import (
    Flask, render_template, request, redirect,
    url_for, session, flash, abort
)

from werkzeug.security import generate_password_hash, check_password_hash
from helpers import login_required


app = Flask(__name__)

app.secret_key = os.environ.get(
    "SECRET_KEY",
    "codequest-development-secret-change-later"
)

DATABASE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "codequest.db"
)


def get_db():
    db = sqlite3.connect(DATABASE)
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA foreign_keys = ON")
    return db


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")

        if not username or not email or not password:
            flash("Please fill in all required fields.")
            return redirect(url_for("register"))

        if password != confirm_password:
            flash("Passwords do not match.")
            return redirect(url_for("register"))

        if len(password) < 8:
            flash("Password must contain at least 8 characters.")
            return redirect(url_for("register"))

        password_hash = generate_password_hash(password)
        db = get_db()

        try:
            db.execute(
                """
                INSERT INTO users (username, email, password_hash)
                VALUES (?, ?, ?)
                """,
                (username, email, password_hash)
            )
            db.commit()
            flash("Registration successful! Please log in.")
            return redirect(url_for("login"))

        except sqlite3.IntegrityError:
            flash("Username or email already exists.")
            return redirect(url_for("register"))

        finally:
            db.close()

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        db = get_db()
        user = db.execute(
            "SELECT * FROM users WHERE username = ?",
            (username,)
        ).fetchone()
        db.close()

        if user and check_password_hash(user["password_hash"], password):
            session.clear()
            session["user_id"] = user["id"]
            session["username"] = user["username"]
            flash("Welcome back!")
            return redirect(url_for("dashboard"))

        flash("Invalid username or password.")
        return redirect(url_for("login"))

    return render_template("login.html")


# PROGRESS DASHBOARD
@app.route("/dashboard")
@login_required
def dashboard():
    db = get_db()

    stats = db.execute(
        """
        SELECT
            COUNT(*) AS total_attempts,
            SUM(CASE WHEN is_correct = 1 THEN 1 ELSE 0 END) AS correct_answers,
            SUM(CASE WHEN is_correct = 0 THEN 1 ELSE 0 END) AS incorrect_answers,
            COUNT(DISTINCT question_id) AS questions_attempted
        FROM attempts
        WHERE user_id = ?
        """,
        (session["user_id"],)
    ).fetchone()

    total = stats["total_attempts"] or 0
    correct = stats["correct_answers"] or 0
    incorrect = stats["incorrect_answers"] or 0
    questions_attempted = stats["questions_attempted"] or 0

    accuracy = round((correct / total) * 100, 1) if total else 0

    db.close()

    return render_template(
        "dashboard.html",
        username=session.get("username"),
        total_attempts=total,
        correct_answers=correct,
        incorrect_answers=incorrect,
        questions_attempted=questions_attempted,
        accuracy=accuracy
    )


@app.route("/logout")
@login_required
def logout():
    session.clear()
    flash("You have logged out successfully.")
    return redirect(url_for("home"))


@app.route("/questions")
@login_required
def questions():
    db = get_db()

    language = request.args.get("language", "")
    difficulty = request.args.get("difficulty", "")

    query = "SELECT * FROM questions WHERE 1=1"
    params = []

    if language in ["Python", "C", "SQL"]:
        query += " AND language = ?"
        params.append(language)

    if difficulty in ["Beginner", "Intermediate", "Advanced"]:
        query += " AND difficulty = ?"
        params.append(difficulty)

    query += " ORDER BY id"

    question_list = db.execute(query, params).fetchall()
    db.close()

    return render_template("questions.html", questions=question_list)


@app.route("/question/<int:question_id>")
@login_required
def question_detail(question_id):
    db = get_db()

    question = db.execute(
        "SELECT * FROM questions WHERE id = ?",
        (question_id,)
    ).fetchone()

    if question is None:
        db.close()
        abort(404)

    options = db.execute(
        """
        SELECT id, option_text, is_correct
        FROM options
        WHERE question_id = ?
        """,
        (question_id,)
    ).fetchall()

    db.close()

    return render_template(
        "question.html",
        question=question,
        options=options,
        submitted=False
    )


@app.route("/question/<int:question_id>/submit", methods=["POST"])
@login_required
def submit_answer(question_id):
    selected_option_id = request.form.get("option_id", type=int)

    db = get_db()

    question = db.execute(
        "SELECT * FROM questions WHERE id = ?",
        (question_id,)
    ).fetchone()

    if question is None:
        db.close()
        abort(404)

    options = db.execute(
        """
        SELECT id, option_text, is_correct
        FROM options
        WHERE question_id = ?
        """,
        (question_id,)
    ).fetchall()

    selected_option = None

    for option in options:
        if option["id"] == selected_option_id:
            selected_option = option
            break

    if selected_option is None:
        db.close()
        flash("Please select a valid answer.")
        return redirect(url_for("question_detail", question_id=question_id))

    is_correct = selected_option["is_correct"]

    db.execute(
        """
        INSERT INTO attempts
        (user_id, question_id, selected_option_id, is_correct)
        VALUES (?, ?, ?, ?)
        """,
        (
            session["user_id"],
            question_id,
            selected_option_id,
            is_correct
        )
    )

    db.commit()
    db.close()

    return render_template(
        "question.html",
        question=question,
        options=options,
        selected_option_id=selected_option_id,
        is_correct=is_correct,
        submitted=True
    )


@app.route("/mistakes")
@login_required
def mistakes():
    db = get_db()

    mistake_list = db.execute(
        """
        SELECT
            attempts.question_id,
            questions.topic,
            questions.language,
            questions.question_text,
            options.option_text,
            attempts.attempted_at
        FROM attempts
        JOIN questions
            ON attempts.question_id = questions.id
        JOIN options
            ON attempts.selected_option_id = options.id
        WHERE attempts.user_id = ?
        AND attempts.is_correct = 0
        ORDER BY attempts.attempted_at DESC
        """,
        (session["user_id"],)
    ).fetchall()

    db.close()

    return render_template("mistakes.html", mistakes=mistake_list)


if __name__ == "__main__":
    app.run(debug=True)


