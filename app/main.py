from fastapi import FastAPI
from app.routers import todos
app = FastAPI(title="FastAPI learning", description="Learning FastAPI", version="1.0.0")
app.include_router(todos.router)
@app.get("/health")
async def health_check():
    return {"status": "ok"}