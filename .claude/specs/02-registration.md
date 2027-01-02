# Spec: Registration

## Overview
Make the existing sign-up form work. `templates/register.html` already POSTs
`name`, `email` and `password` to `/register`, but the route accepts only GET, so submitting it returns 405. This step validates the input, stores a new user with a hashed password and sends them to the sign-in page with a confirmation (success message).
It is the first feature that writes user data, and later authentication and expense features depend on real accounts existing.

## Depends on
- Step 1 — Database setup (`users` table, `get_db()`, `init_db()`)

## Routes
No new paths. Two existing routes change:
- `GET /register` — show the registration form — public
- `POST /register` — validate and create the account — public
- `GET /login` — also shows a success message when reached with `?registered=1` — public

- `POST /login` — check credentials and start a session — public

Sign-in was added to this step after the first review. Logout, route protection
and a signed-in navbar are still **out of scope**.

## Database changes
No database changes. The `users` table in `database/db.py` already has `name`,
`email` (`UNIQUE`), `password_hash` and `created_at`.

A new helper, `create_user(name, email, password)`, goes in `database/db.py`.
It hashes the password, inserts the row, returns the new user id and closes the
connection. A duplicate email raises `sqlite3.IntegrityError`.

`get_user_by_email(email)` returns the user's `id` and `password_hash`, or `None`.

## Templates
- **Create:** none
- **Modify:**
  - `templates/register.html` — refill `name` and `email` after a failed submit
    (never the password); add `minlength="8"` to the password input; use
    `url_for('register')` for the form action
  - `templates/login.html` — show a success message when one is passed

## Files to change
- `app.py`
- `database/db.py`
- `templates/register.html`
- `templates/login.html`
- `static/css/style.css`

## Files to create
None.

## New dependencies
No new dependencies.

## Rules for implementation
- No SQLAlchemy or ORMs
- Parameterised queries only
- Passwords hashed with werkzeug
- Use CSS variables — never hardcode hex values
- All templates extend `base.html`
- SQL lives in `database/db.py`, not in route functions
- Strip whitespace from `name` and `email`, and lowercase `email`. Do not strip
  the password
- Validate on the server, even where the browser also validates:

  | Condition | Error message |
  |---|---|
  | Any field empty | All fields are required. |
  | Email not shaped like `name@domain.tld` | Enter a valid email address. |
  | Password shorter than 8 characters | Password must be at least 8 characters. |
  | Email already registered | An account with that email already exists. |

- Detect duplicates by catching `sqlite3.IntegrityError`, not only by checking
  with a `SELECT` first
- On a validation error, re-render `register.html` with `error` and HTTP 400
- On success, redirect to `url_for('login', registered=1)` so a page refresh
  does not resubmit the form
- Registering does not log the user in. Do not use `flash()`
- `SECRET_KEY` comes from the environment, with a development-only fallback
- Sign-in checks the password with `check_password_hash`, stores only `user_id`
  in the session and redirects to `/profile`
- Sign-in errors return HTTP 401 and keep the email filled in: `All fields are
  required.`, `No account found with that email.` or `Password mismatch`
- The success message uses a new `.auth-success` class built from `--accent`,
  `--accent-light` and the radius variables

## Definition of done
- [ ] `GET /register` shows the form
- [ ] Submitting valid details redirects to `/login?registered=1`, which shows a success message
- [ ] The new row in `users` has a lowercase email and a hashed password
- [ ] Registering `demo@spendly.com`, in any letter case, shows the duplicate error
- [ ] A 7-character password is rejected, also when sent with `curl`
- [ ] Blank or whitespace-only fields are rejected
- [ ] After an error, name and email stay filled in and the password is empty
- [ ] A failed submit adds no row to `users`
- [ ] Visiting `/login` without the query parameter shows no success message
- [ ] Signing in with a wrong password shows `Password mismatch`
- [ ] Signing in with the right password redirects to `/profile`
- [ ] Signing in with an unknown email shows that no account was found
- [ ] The app starts and the other pages still load
