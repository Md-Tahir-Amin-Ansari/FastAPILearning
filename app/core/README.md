# `app/core/`

App-wide utilities and configuration that aren't tied to a single feature or route.

## Files

- **`config.py`** — Loads environment variables from `.env` (`DATABASE_URL`, `SECRET_KEY`, `ALGORITHM`, `ACCESS_TOKEN_EXPIRE_MINUTES`) with type checking via `pydantic-settings` (like a type-safe `process.env`).
- **`core.py`** — Security helpers: hashing/verifying passwords with `bcrypt`, and creating/decoding JWT access tokens.

*(Shared HTTP error objects live in `app/excpetions/`.)*
