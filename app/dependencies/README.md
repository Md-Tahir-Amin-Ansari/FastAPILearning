# `app/dependencies/`

Reusable helper functions that FastAPI automatically runs *before* a route handler and passes into it via `Depends(...)`.

In Express terms, this is like route-level middleware (e.g., `requireAuth` or a query validator)—except instead of attaching data onto `req.user`, FastAPI passes the return value directly as a function parameter (e.g., `current_user: dict = Depends(authenticate)`).

## Files

- **`auth.py`** — `authenticate`: reads the `Authorization: Bearer <token>` header, decodes the JWT, and returns the current user (or raises `401`).
- **`common.py`** — `pagination`: reads and validates `?skip=` and `?limit=` query parameters so list endpoints don't repeat that logic.
