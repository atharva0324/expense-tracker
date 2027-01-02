import sqlite3
from datetime import date
from pathlib import Path

from werkzeug.security import generate_password_hash

DB_PATH = Path(__file__).resolve().parent.parent / "expense_tracker.db"


def get_db():
    """Return a SQLite connection. The caller is responsible for closing it."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db():
    """Create the tables if they do not exist yet."""
    conn = get_db()
    try:
        with conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id            INTEGER PRIMARY KEY AUTOINCREMENT,
                    name          TEXT NOT NULL,
                    email         TEXT NOT NULL UNIQUE,
                    password_hash TEXT NOT NULL,
                    created_at    TEXT DEFAULT (datetime('now'))
                )
            """)
            conn.execute("""
                CREATE TABLE IF NOT EXISTS expenses (
                    id          INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id     INTEGER NOT NULL REFERENCES users(id),
                    amount      REAL NOT NULL,
                    category    TEXT NOT NULL,
                    date        TEXT NOT NULL,
                    description TEXT,
                    created_at  TEXT DEFAULT (datetime('now'))
                )
            """)
    finally:
        conn.close()


def create_user(name, email, password):
    """Insert a user and return the new id.

    Raises sqlite3.IntegrityError if the email is already registered.
    """
    conn = get_db()
    try:
        with conn:
            return conn.execute(
                "INSERT INTO users (name, email, password_hash) VALUES (?, ?, ?)",
                (name, email, generate_password_hash(password)),
            ).lastrowid
    finally:
        conn.close()


def get_user_by_email(email):
    """Return the user row for this email, or None."""
    conn = get_db()
    try:
        return conn.execute(
            "SELECT id, password_hash FROM users WHERE email = ?", (email,)
        ).fetchone()
    finally:
        conn.close()


def get_user_by_id(user_id):
    """Return the user's name, email and created_at, or None."""
    conn = get_db()
    try:
        return conn.execute(
            "SELECT name, email, created_at FROM users WHERE id = ?", (user_id,)
        ).fetchone()
    finally:
        conn.close()


def get_expenses(user_id):
    """Return this user's expenses, newest first."""
    conn = get_db()
    try:
        return conn.execute(
            "SELECT date, description, category, amount FROM expenses"
            " WHERE user_id = ? ORDER BY date DESC, id DESC",
            (user_id,),
        ).fetchall()
    finally:
        conn.close()


def seed_db():
    """Insert a demo user and sample expenses, only into an empty database."""
    conn = get_db()
    try:
        # One transaction, so a failure leaves no half-seeded database.
        with conn:
            if conn.execute("SELECT 1 FROM users LIMIT 1").fetchone():
                return

            user_id = conn.execute(
                "INSERT INTO users (name, email, password_hash) VALUES (?, ?, ?)",
                ("Demo User", "demo@spendly.com", generate_password_hash("demo123")),
            ).lastrowid

            # (day of month, amount, category, description); days stay within 28
            samples = [
                (1, 250.0, "Food", "Lunch"),
                (4, 120.0, "Transport", "Metro card top-up"),
                (7, 1850.0, "Bills", "Electricity bill"),
                (11, 600.0, "Health", "Pharmacy"),
                (15, 450.0, "Entertainment", "Movie tickets"),
                (19, 2200.0, "Shopping", "New shoes"),
                (23, 300.0, "Other", "Birthday gift"),
                (27, 780.5, "Food", "Groceries"),
            ]
            today = date.today()
            conn.executemany(
                "INSERT INTO expenses (user_id, amount, category, date, description)"
                " VALUES (?, ?, ?, ?, ?)",
                [
                    (user_id, amount, category, today.replace(day=day).isoformat(), description)
                    for day, amount, category, description in samples
                ],
            )
    finally:
        conn.close()
