from app.database.db import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime
from sqlalchemy import String, func

class User(Base):
    __tablename__="users"
    id: Mapped[int]  = mapped_column(primary_key=True)
    username: Mapped[str]= mapped_column(String(50),unique=True, index=True) 
    email: Mapped[str]= mapped_column(String(50),unique=True, index=True) 
    created_at: Mapped[datetime]= mapped_column(server_default=func.now())
    hashed_password: Mapped[str]
    todos: Mapped[list["Todo"]] = relationship(back_populates="owner")

# Python-only shortcut (no Postgres column). Gives user.todos;
# back_populates names the matching attribute ("owner") on the OTHER class (Todo).