from app.database.db import Base
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime
from 
class Todo(Base):
    __tablename__="todos"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(20))
    description: Mapped[str | None]
    completed: Mapped[bool] = mapped_column(default=False, server_default="false")
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    due_date: Mapped[datetime]
    owner_id: Mapped[int]
    tags: Mapped[ENUM]
    child_tasks: Mapped[list]
    priority: Mapped[ENUM]