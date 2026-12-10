from pydantic import BaseModel, Field
from enum import Enum
from typing import Optional
from datetime import date
# name(something,something,..) means that name is 
# inherting from everything inside bracket
class Priority(str, Enum):
    LOW='low'
    MEDIUM='medium'
    HIGH='high'

class Tags(str, Enum):
    WORK='work'
    PERSONAL='personal'
    SHOPPING='shopping'
    HEALTH='health'
    ENTERTAINMENT='entertainment'
    OTHERS='others'

class TodoBase(BaseModel):
    title: str
    description: str
    completed: bool = False
    priority: Priority = Priority.MEDIUM
    due_date: date | None = None
    tag: Tags | None = None

class TodoCreate(TodoBase):
    pass

class TodoResponse(TodoBase):
    id: int
    owner_id: int

class TodoUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    completed: bool | None = None
    priority: Priority | None = None
    due_date: date | None = None
    tag: Tags | None = None