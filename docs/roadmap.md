# FastAPI + Python Learning Roadmap

Tailored for a developer with a TypeScript, Express, Node.js, React, and Next.js background, aimed at building production-ready backend engineering skills.

---

## Phase 1: Python Refresher & Tooling (Days 1–3)
*Goal: Get comfortable with modern Python syntax by mapping it to TypeScript.*

- **Environment & Tooling**: `venv` / `uv` (like `npm` + `node_modules`), `pip`, `requirements.txt` / `pyproject.toml`.
- **Type Hints**: `str`, `int`, `bool`, `list[str]`, `dict[str, Any]`, `Optional[str]` / `str | None` (Python's equivalent of TypeScript types).
- **Data Structures & Control Flow**: List/dict comprehensions, unpacking, `dataclasses`, f-strings.
- **Async Python**: `async def` & `await` (same event-loop mental model as Node.js).
- **Mini-task**: Write a small typed Python script that fetches or processes JSON data asynchronously.

---

## Phase 2: FastAPI Core (Week 1)
*Goal: Build your first REST APIs and see how Express concepts map to FastAPI.*

- **App Setup & Uvicorn**: `FastAPI()` instance, running with `uvicorn main:app --reload` (like `nodemon`).
- **Routing & Parameters**:
  - Path params (`/items/{id}` ↔ Express `/items/:id`)
  - Query params (`skip: int = 0, limit: int = 10`)
- **Pydantic v2**: Request body validation, response models (`response_model`), field constraints (`Field(min_length=3)`), custom validators (like **Zod** in TypeScript).
- **Status Codes & Error Handling**: `HTTPException`, custom exception handlers.
- **Interactive Docs**: Swagger UI (`/docs`) and ReDoc (`/redoc`) — generated automatically from your type hints.
- **Mini-project**: In-memory **Todo CRUD API** with full Pydantic validation.

---

## Phase 3: Dependency Injection, Middleware & Auth (Week 2)
*Goal: Master FastAPI's `Depends` system and implement real authentication.*

- **Middleware**: CORS (`CORSMiddleware`), request logging/timing middleware (like Express `app.use(...)`).
- **Dependency Injection (`Depends`)**: FastAPI's replacement for most Express middleware — reusable auth checks, pagination, DB session injection.
- **Authentication & Sessions**:
  - Password hashing with `passlib` / `bcrypt`.
  - **JWT Auth** (OAuth2 `OAuth2PasswordBearer`, access + refresh tokens).
  - **Cookie-based Sessions** (`Response.set_cookie`, `httponly=True`, `samesite="lax"`).
- **Mini-project**: Add **User Registration, Login, and Protected Routes** to your Todo API (each user only sees their own todos).

---

## Phase 4: Databases & Migrations (Week 3)
*Goal: Replace in-memory storage with a real relational database.*

- **SQLAlchemy 2.0 (Async)** or **SQLModel**: Defining tables/models, relationships (one-to-many: User → Todos).
- **Alembic**: Database schema migrations (like **Prisma Migrate**).
- **Repository / Service Pattern**: Clean folder structure (`routers/`, `models/`, `schemas/`, `services/`, `core/config.py`).
- **Environment Config**: `pydantic-settings` for `.env` management (type-safe `process.env`).
- **Mini-project**: Upgrade your Todo + Auth API to **PostgreSQL** (or SQLite first, then Postgres) with Alembic migrations.

---

## Phase 5: Testing, Background Tasks & Performance (Week 4)
*Goal: Write production-grade, reliable code.*

- **Automated Testing**: `pytest` + `httpx.AsyncClient` / `TestClient` (unit & integration tests for routes and auth).
- **Background Tasks**: FastAPI `BackgroundTasks` (e.g., sending welcome emails) + intro to **Redis / Celery** for heavy jobs.
- **Caching & Rate Limiting**: Using Redis to cache frequent queries and rate-limit endpoints.
- **Pagination, Filtering & Sorting**: Clean query patterns for list endpoints.

---

## Phase 6: Deployment & Portfolio Capstone (Week 5)
*Goal: Ship a production-ready project for your resume and GitHub.*

- **Docker**: `Dockerfile` + `docker-compose.yml` (FastAPI + PostgreSQL + Redis).
- **CI/CD**: GitHub Actions to run `pytest` and linting (`ruff`) on every push.
- **Deploy**: Render / Railway / Fly.io, and optionally connect a **Next.js** frontend to your FastAPI backend.
