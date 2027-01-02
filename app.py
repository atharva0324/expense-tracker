import os
import re
import sqlite3
from datetime import date

from flask import Flask, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash

from database.db import (
    create_user,
    get_db,
    get_expenses,
    get_user_by_email,
    get_user_by_id,
    init_db,
    seed_db,
)

app = Flask(__name__)
# The fallback is for local development only; set SECRET_KEY when deploying.
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-only-secret-key")

EMAIL_PATTERN = re.compile(r"[^@\s]+@[^@\s]+\.[^@\s]+")

with app.app_context():
    init_db()
    seed_db()


# ------------------------------------------------------------------ #
# Routes                                                              #
# ------------------------------------------------------------------ #

@app.route("/")
def landing():
    return render_template("landing.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if session.get("user_id"):
        return redirect(url_for("profile"))

    if request.method == "GET":
        return render_template("register.html")

    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip().lower()
    password = request.form.get("password", "")

    error = None
    if not name or not email or not password.strip():
        error = "All fields are required."
    elif not EMAIL_PATTERN.fullmatch(email):
        error = "Enter a valid email address."
    elif len(password) < 8:
        error = "Password must be at least 8 characters."
    else:
        try:
            create_user(name, email, password)
        except sqlite3.IntegrityError:
            error = "An account with that email already exists."

    if error:
        return render_template("register.html", error=error, name=name, email=email), 400

    return redirect(url_for("login", registered=1))


@app.route("/login", methods=["GET", "POST"])
def login():
    if session.get("user_id"):
        return redirect(url_for("profile"))

    if request.method == "GET":
        success = None
        if request.args.get("registered") == "1":
            success = "Account created. Please sign in."
        return render_template("login.html", success=success)

    email = request.form.get("email", "").strip().lower()
    password = request.form.get("password", "")

    error = None
    if not email or not password:
        error = "All fields are required."
    else:
        user = get_user_by_email(email)
        if user is None:
            error = "No account found with that email."
        elif not check_password_hash(user["password_hash"], password):
            error = "Password mismatch"

    if error:
        return render_template("login.html", error=error, email=email), 401

    session.clear()
    session["user_id"] = user["id"]
    return redirect(url_for("profile"))


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("landing"))


@app.route("/profile")
def profile():
    user_id = session.get("user_id")
    if not user_id:
        return redirect(url_for("login"))

    user = get_user_by_id(user_id)
    if user is None:
        # Clear first, or /login would send the visitor straight back here.
        session.clear()
        return redirect(url_for("login"))

    expenses = get_expenses(user_id)

    totals = {}
    for expense in expenses:
        category = expense["category"]
        totals[category] = totals.get(category, 0) + expense["amount"]
    categories = [
        {"name": name, "amount": amount}
        for name, amount in sorted(totals.items(), key=lambda item: item[1], reverse=True)
    ]

    return render_template(
        "profile.html",
        user={
            "name": user["name"],
            "email": user["email"],
            "initials": "".join(word[0] for word in user["name"].split()[:2]).upper(),
            "member_since": date.fromisoformat(user["created_at"][:10]).strftime("%B %Y"),
        },
        stats={
            "total": sum(totals.values()),
            "count": len(expenses),
            "top_category": categories[0]["name"] if categories else "—",
        },
        transactions=[
            {
                "date": date.fromisoformat(expense["date"]).strftime("%d %b %Y"),
                "description": expense["description"],
                "category": expense["category"],
                "amount": expense["amount"],
            }
            for expense in expenses
        ],
        categories=categories,
    )


@app.route("/terms")
def terms():
    return render_template("terms.html")


@app.route("/privacy")
def privacy():
    return render_template("privacy.html")


# ------------------------------------------------------------------ #
# Placeholder routes — students will implement these                  #
# ------------------------------------------------------------------ #

@app.route("/expenses/add")
def add_expense():
    return "Add expense — coming in Step 7"


@app.route("/expenses/<int:id>/edit")
def edit_expense(id):
    return "Edit expense — coming in Step 8"


@app.route("/expenses/<int:id>/delete")
def delete_expense(id):
    return "Delete expense — coming in Step 9"


if __name__ == "__main__":
    app.run(debug=True, port=5001)
