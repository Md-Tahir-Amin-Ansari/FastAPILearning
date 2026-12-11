# `app/schemas/`

**API input & output shapes (Pydantic schemas).**

Every class here defines the exact JSON shape an endpoint accepts in a request or sends back in a response—just like **Zod** schemas in TypeScript/Express.

## Why are there BOTH `schemas/` and `models/`?

They solve two different jobs:

- **`schemas/` (here)** = **The API contract (JSON in / JSON out).** Validates incoming request bodies (returning `422` automatically if fields are missing or invalid) and filters outgoing responses so private fields don't leak.
- **`models/`** = **The database tables (PostgreSQL).** Defines actual SQL columns, indexes, and server defaults via SQLAlchemy (like **Prisma** or **Mongoose**).

One database table often needs several API schemas:
- `TodoCreate` — what the user sends on `POST /todos` (no `id` or `owner_id`, since the server assigns those).
- `TodoUpdate` — what the user sends on `PATCH/PUT` (every field optional so partial updates work).
- `TodoResponse` — what the API sends back (includes `id` and `owner_id`).
- `UserCreate` accepts `password`, while `UserResponse` only exposes `id` and `username` (never `hashed_password`).

## Files

- **`auth.py`** — `UserCreate`, `UserResponse`, `Token`.
- **`todos.py`** — `Priority` & `Tags` enums, `TodoBase`, `TodoCreate`, `TodoResponse`, `TodoUpdate`.
