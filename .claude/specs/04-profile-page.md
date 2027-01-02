# Spec: Profile Page

## Overview
Replace the `/profile` placeholder with a page showing the signed-in user's
details and spending. Signing in already redirects to `/profile`, so this is the
first thing a user sees. It is also the first page that reads expense data and
the first that requires sign-in. The page shows real data from the database: a
user card, three summary figures, a transaction list and a breakdown of
spending by category. Adding, editing and deleting expenses come in later steps.

## Depends on
- Step 1 — Database setup (`users` and `expenses` tables, seed data)
- Step 2 — Registration and sign-in (session holds `user_id`)
- Step 3 — Login and logout (`/logout`, signed-in navbar)

## Routes
No new routes. One existing route changes:
- `GET /profile` — replace the placeholder with the profile page — logged-in

Signed-out visitors are redirected to `/login`. If the session's `user_id` no
longer matches a user, clear the session before redirecting, so `/login` does not
send the visitor straight back.

## Database changes
No database changes. The existing `users` and `expenses` tables in
`database/db.py` hold everything the page needs.

Two read helpers go in `database/db.py`, each closing its connection:
- `get_user_by_id(user_id)` — returns `name`, `email` and `created_at`, or `None`
- `get_expenses(user_id)` — returns `date`, `description`, `category` and
  `amount` for that user only, newest first

## Templates
- **Create:** `templates/profile.html`, containing:
  - a user card: initials avatar, name, email and "Member since <Month Year>"
  - summary figures: total spent, number of transactions and top category
  - a "Recent transactions" table of all the user's expenses: date, description,
    category badge and amount
  - a "Spending by category" list, largest first, with an amount and a
    proportional bar for each category
- **Modify:** `templates/base.html` — wrap the "Profile" link text in a
  `nav_user` block, which the profile page overrides with the user's name

## Files to change
- `app.py`
- `database/db.py`
- `templates/base.html`
- `static/css/style.css`
- `CLAUDE.md` — mark Step 4 done and update the notes on the database helpers,
  route protection and the navbar

## Files to create
- `templates/profile.html`

## New dependencies
No new dependencies.

## Rules for implementation
- No SQLAlchemy or ORMs
- Parameterised queries only
- Passwords hashed with werkzeug
- Use CSS variables — never hardcode hex values
- All templates extend `base.html`
- SQL lives in `database/db.py`, not in route functions
- Take the user id from the session only, never from the URL or a form
- Never pass `password_hash` to the template
- Show amounts as ₹ with thousands separators and two decimals
- Show transaction dates as `DD Mon YYYY`
- Profile styles go in their own commented section of `style.css`
- The page must work without JavaScript
- Protect `/profile` only; the expense routes belong to later steps

## Definition of done
- [ ] Visiting `/profile` while signed out redirects to `/login`
- [ ] Signing in as `demo@spendly.com` shows that user's name, email, initials
      and joining month
- [ ] The total and transaction count match the demo user's rows in `expenses`
- [ ] The top category is the one with the highest total
- [ ] Transactions are listed newest first, with formatted dates and ₹ amounts
- [ ] The category amounts add up to the total spent
- [ ] A newly registered user sees ₹0.00, 0 transactions, "—" as top category
      and "No expenses yet."
- [ ] One user never sees another user's expenses
- [ ] The navbar shows the user's name on the profile page
- [ ] The page has no horizontal page scroll in a phone-width window
- [ ] The app starts and the other pages still load
