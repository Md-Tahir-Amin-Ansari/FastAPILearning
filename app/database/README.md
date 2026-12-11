# `app/database/`

Everything needed to connect your app to PostgreSQL and manage database sessions safely.

## Files

- **`db.py`** — Sets up:
  - `engine`: a reusable pool of async Postgres connections so each request doesn't open a brand-new connection.
  - `SessionMaker`: creates an isolated database session (transaction) per request.
  - `Base`: the parent class that all table classes in `app/models/` inherit from so SQLAlchemy knows about your tables.
  - `get_db()`: a `Depends(get_db)` helper that opens a session for a request and guarantees it closes afterward, even if an error happens.
