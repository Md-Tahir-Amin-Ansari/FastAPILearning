# `app/models/`

**Database tables (SQLAlchemy ORM models).**

Every class here describes a real table and its columns inside PostgreSQL—like your **Prisma schema** or **Mongoose models** in Node/TypeScript.

## Why are there BOTH `models/` and `schemas/`?

Because **what you store in PostgreSQL** and **what you send/receive over HTTP** should not be identical:

| Folder | Role | Express / TS equivalent | Example (`User`) |
| --- | --- | --- | --- |
| **`models/`** (here) | Database table columns & defaults | Prisma / Mongoose | Stores `id`, `username`, `email`, `hashed_password`, `created_at` |
| **`schemas/`** | API request & response JSON shapes | Zod | `UserCreate` takes `password`; `UserResponse` returns only `id` and `username` (hiding `hashed_password`!) |

- **Security:** `User` in `models/` has `hashed_password`, which should never be returned in JSON.
- **Different shapes per endpoint:** Creating a todo, updating a todo, and returning a todo all need different fields, even though they map to one `Todo` table.

## Files

- **`user.py`** — `User` table (`users`).
- **`todos.py`** — `Todo` table (`todos`).
