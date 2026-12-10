# FastAPI Learning

A hands-on project to learn FastAPI, Pydantic, PostgreSQL, and production backend patterns.

## Setup & Running the Server

1. **Activate the virtual environment:**
   ```bash
   source .venv/bin/activate
   ```

2. **Install dependencies (if on a new machine):**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the development server:**
   ```bash
   fastapi dev app/main.py
   ```

4. **Open the API docs:**
   - Swagger UI: http://127.0.0.1:8000/docs
   - Health check: http://127.0.0.1:8000/health


## Database (PostgreSQL via Docker)

### First-time setup (new machine / fresh clone)
```bash
docker run -d \
  --name fastapi-postgres \
  -e POSTGRES_USER=postgres \
  -e POSTGRES_PASSWORD=postgres \
  -e POSTGRES_DB=fastapi_todo \
  -p 5432:5432 \
  postgres:16
```

### Daily use
```bash
docker start fastapi-postgres   # Start database
docker stop fastapi-postgres    # Stop database
```