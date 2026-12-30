# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

Spendly is a personal expense tracker (amounts in ₹) built with Flask, Jinja templates and SQLite. It is a step-by-step learning project: the UI shell exists, and the backend is left as numbered steps for the student to implement.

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

- `app.py` creates a module-level `app` (no app factory or blueprints) and holds every route.
- `database/db.py` is currently only comments specifying its intended interface: `get_db()` (SQLite connection with `row_factory` set and foreign keys enabled), `init_db()` (`CREATE TABLE IF NOT EXISTS`) and `seed_db()` (sample development data). Nothing imports it yet. The database file `expense_tracker.db` is gitignored.
- Pages extend `templates/base.html`, which provides the `title`, `head`, `content` and `scripts` blocks. Its navbar always shows the signed-out links; there is no session handling yet.
- All styling is in `static/css/style.css`, organised into commented sections, with colours, fonts and radii defined as CSS variables in `:root`. `static/js/main.js` is an empty placeholder for vanilla JavaScript.

## Implementation status

Known steps, from comments and placeholder responses in the code:

| Step | Feature |
|---|---|
| 1 | Database setup (`database/db.py`) |
| 3 | Logout |
| 4 | Profile page |
| 7 | Add expense |
| 8 | Edit expense |
| 9 | Delete expense |

The login and register forms already POST to `/login` and `/register`, but those routes accept only GET, so submitting either form returns 405. Both templates render an `error` variable when one is passed. Register sends `name`, `email` and `password`; login sends `email` and `password`.
