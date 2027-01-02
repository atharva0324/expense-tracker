# Spec: Login and Logout

## Overview
Complete the sign-in cycle. Signing in (`POST /login`) was already built in
Step 2: it checks the password and stores `user_id` in the session. What is
missing is a way out, and any sign in the interface that a user is signed in.
This step implements `/logout`, makes the navbar reflect the session and keeps
signed-in users off the sign-in and registration pages.

## Depends on
- Step 1 — Database setup
- Step 2 — Registration and sign-in (`POST /login`, session, `SECRET_KEY`)

## Routes
No new paths. Three existing routes change:
- `GET /logout` — replace the placeholder: clear the session and redirect to the
  landing page — public (harmless when signed out)
- `GET, POST /login` — redirect to `/profile` if already signed in — public
- `GET, POST /register` — redirect to `/profile` if already signed in — public

`POST /login` otherwise keeps its current behaviour, including its error
messages. Do not rewrite it.

## Database changes
No database changes.

## Templates
- **Create:** none
- **Modify:**
  - `templates/base.html` — when `session.user_id` is set, the navbar shows
    "Profile" and "Sign out" in place of "Sign in" and "Get started"

## Files to change
- `app.py`
- `templates/base.html`
- `static/css/style.css`, only if needed to keep "Sign out" visible on narrow
  screens
- `CLAUDE.md` — mark Step 3 done and update the notes on the navbar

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
- Logout uses `session.clear()` and redirects with `url_for('landing')`
- Build every link with `url_for`
- `style.css` hides `.nav-links a:not(.nav-cta)` on narrow screens. "Sign out"
  must stay visible there
- Do not protect `/profile` or the expense routes; that belongs to the steps
  that build those pages
- Do not add `flash()`, "remember me" or new packages

## Definition of done
- [ ] After signing in, the navbar shows "Profile" and "Sign out", not "Sign in"
      or "Get started"
- [ ] "Sign out" returns to the landing page with the signed-out navbar
- [ ] After signing out, refreshing any page still shows the signed-out navbar
- [ ] Visiting `/logout` while signed out redirects to the landing page without
      an error
- [ ] While signed in, `/login` and `/register` redirect to `/profile`
- [ ] After signing out, `/login` shows the form again
- [ ] A wrong password still shows `Password mismatch` and does not sign in
- [ ] "Sign out" is visible in a narrow (phone-width) window
- [ ] The app starts and the other pages still load
