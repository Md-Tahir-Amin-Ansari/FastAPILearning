# `app/`

This folder is the main Python package for your FastAPI backend.

- **`main.py`** — The entry point that creates the `FastAPI()` app, attaches middleware, and plugs in all routers.

## Subfolders at a glance

- **`routers/`** — The API endpoints (like Express `routes/`), grouped by feature (`auth`, `todos`).
- **`dependencies/`** — Reusable checks/helpers injected into routes with `Depends(...)` (auth check, pagination).
- **`middleware/`** — Code that runs on *every* request/response (like Express `app.use(...)`), e.g. request timing.
- **`models/`** — **Database tables** (SQLAlchemy ORM). Defines what columns live in PostgreSQL.
- **`schemas/`** — **API JSON shapes** (Pydantic). Validates incoming request JSON and filters outgoing response JSON. *(See `models/` vs `schemas/` READMEs for why both exist.)*
- **`database/`** — PostgreSQL engine, session factory, and `get_db` connection helper.
- **`core/`** — App-wide config (`.env` settings) and security utilities (password hashing, JWTs).
- **`excpetions/`** — Reusable `HTTPException` error objects shared across routes and dependencies.
