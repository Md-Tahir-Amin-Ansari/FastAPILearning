from fastapi import FastAPI
from app.routers import todos,auth
from fastapi.middleware.cors import CORSMiddleware
from app.middleware.timing import add_process_time_header
app = FastAPI(title="FastAPI learning", description="Learning FastAPI", version="1.0.0")
app.include_router(todos.router)
app.include_router(auth.router)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Next.js / React dev server
    allow_credentials=True,                   # Needed for cookies!
    allow_methods=["*"],
    allow_headers=["*"],
)
app.middleware("http")(add_process_time_header)
@app.get("/health")

async def health_check():
    return {"status": "ok"}