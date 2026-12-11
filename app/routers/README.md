# `app/routers/`

Your API endpoints (routes), grouped by feature—just like `routes/` files in Express (`express.Router()`).

Each router receives HTTP requests, uses **`schemas/`** to validate inputs and format outputs, uses **`dependencies/`** for shared checks (like auth or pagination), and gets plugged into `app/main.py` via `app.include_router(...)`.

## Files

- **`auth.py`** — `/auth` routes: `POST /auth/register`, `POST /auth/login`, and `GET /auth/me`.
- **`todos.py`** — `/todos` routes: CRUD endpoints (`GET`, `POST`, `PUT`, `PATCH`, `DELETE`) for a user's todos.
