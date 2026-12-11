# `app/excpetions/`

Shared, reusable HTTP error objects so you don't have to copy-paste `HTTPException(...)` status codes and messages across multiple files.

*(Note: folder name currently has a typo `excpetions` instead of `exceptions`.)*

## Files

- **`exceptions.py`** — Pre-built `HTTPException` instances like `CREDENTIALS_EXCEPTION` (`401 Unauthorized`) and `DUPLICATE_CREDENTIAL_EXCEPTION` (`401` when username/email is already registered).
