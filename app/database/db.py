from sqlalchemy.ext.asyncio import create_async_engine,AsyncSession, async_sessionmaker
from app.core.config import settings
from sqlalchemy.orm import DeclarativeBase

db_url = settings.DATABASE_URL
# Engine: manages a reusable pool of Postgres connections so each request
# doesn't pay the cost of opening a brand-new connection. Connects lazily
# on the first query; echo=True prints generated SQL to the terminal.
engine = create_async_engine(db_url,echo=True)
# SessionMaker: factory that creates a fresh, isolated AsyncSession per
# request so concurrent requests never share a transaction.
# expire_on_commit=False keeps object fields (e.g., item.id) in memory
# after commit() instead of wiping them and forcing an async-unsafe reload.

SessionMaker = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False
)
# Base: central registry (Base.metadata) that tracks all table models
# inheriting from it so SQLAlchemy and Alembic know your database schema.
class Base(DeclarativeBase):
    pass
# get_db: FastAPI yield dependency that opens a session per request and
# guarantees async with closes it afterward—even if the route raises an error.
async def get_db():
    async with SessionMaker() as session:
        yield session