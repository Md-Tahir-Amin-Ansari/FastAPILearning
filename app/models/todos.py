from app.database.db import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime
from sqlalchemy import String,ForeignKey, func
from app.core.enums import Priority , Tags


class Todo(Base):
    __tablename__="todos"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(50))
    description: Mapped[str | None]
    completed: Mapped[bool] = mapped_column(default=False, server_default="false")
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    due_date: Mapped[datetime | None]
    owner_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))
    owner: Mapped["User"]=relationship(back_populates="todos")
    tag: Mapped[Tags | None]
    priority: Mapped[Priority | None] = mapped_column(default=Priority.MEDIUM)

# Python-only shortcut (no Postgres column). Gives todo.owner;
# back_populates names the matching attribute ("todos") on the OTHER class (User).