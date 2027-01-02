# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

Spendly is a personal expense tracker (amounts in ₹) built with Flask, Jinja templates and SQLite. It is a step-by-step learning project: database setup, registration, sign-in, logout and the profile page work, and the remaining features are numbered steps for the student to implement.

## Commands

Use the project virtualenv in `.venv`. Shell activation does not persist between tool calls, so call its Python directly.

```bash
# Set up
python3 -m venv .venv && .venv/bin/python -m pip install -r requirements.txt

# Run the dev server (debug mode with auto-reload) at http://localhost:5001
.venv/bin/python app.py

# Run all tests, one file, or one test
.venv/bin/python -m pytest
.venv/bin/python -m pytest tests/test_file.py
.venv/bin/python -m pytest tests/test_file.py::test_name
```

There are no tests yet, and no linter or build step is configured. Use `python -m pytest` rather than bare `pytest`, so the repo root is importable (`from app import app`). `pytest-flask` is installed; its `client` fixture requires an `app` fixture, which needs to be defined in a `conftest.py`.

## Architecture

- `app.py` creates a module-level `app` (no app factory or blueprints) and holds every route. Importing it runs `init_db()` and `seed_db()`.
- `database/db.py` holds all SQL, using `sqlite3` with parameterised queries (no ORM): `get_db()` (the caller closes the connection), `init_db()`, `create_user()` (raises `sqlite3.IntegrityError` on a duplicate email), `get_user_by_email()`, `get_user_by_id()`, `get_expenses()` and `seed_db()`. The database file `expense_tracker.db` is gitignored. Tests should point `database.db.DB_PATH` at a temporary file before importing `app`.
- Authentication: passwords are hashed with werkzeug, emails are stored lowercase, and sign-in stores `user_id` in the session. `/logout` clears it, and signed-in users are redirected from `/login` and `/register` to `/profile`. `SECRET_KEY` comes from the environment, with a development-only fallback. `/profile` is the only protected route; it redirects signed-out visitors to `/login` and shows only the signed-in user's data.
- Pages extend `templates/base.html`, which provides the `title`, `head`, `content` and `scripts` blocks. Its navbar shows "Profile" and "Sign out" when `session.user_id` is set, and "Sign in" and "Get started" otherwise. The profile page overrides the `nav_user` block to show the user's name in place of "Profile". `base.html` loads Lucide icons (pinned version, from unpkg) on every page.
- Styling is in `static/css/style.css`, organised into commented sections, with colours, fonts and radii defined as CSS variables in `:root`; use those instead of hex values. The landing page also loads `static/css/landing.css`. `static/js/main.js` is an empty placeholder for vanilla JavaScript.
- Feature specs live in `.claude/specs/`, and the custom slash commands (including `/create-spec`) in `.claude/commands/`.

## Implementation status

Known steps, from the specs and from placeholder responses in the code:

| Step | Feature | Status |
|---|---|---|
| 1 | Database setup | Done |
| 2 | Registration and sign-in | Done |
| 3 | Login and logout | Done |
| 4 | Profile page | Done |
| 7 | Add expense | Placeholder |
| 8 | Edit expense | Placeholder |
| 9 | Delete expense | Placeholder |
