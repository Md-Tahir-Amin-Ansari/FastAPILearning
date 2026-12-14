from fastapi import APIRouter, HTTPException, status, Depends
from app.schemas.todos import TodoBase, Tags, TodoCreate, TodoResponse, TodoUpdate
from app.dependencies.common import pagination
from app.dependencies.auth import authenticate
from sqlalchemy.ext.asyncio import AsyncSession
from app.database.db import get_db
from app.models.todos import Todo
from sqlalchemy import select

router = APIRouter(prefix='/todos', tags=['todos'])

todo_db: list[TodoResponse] = []
next_id: int = 1

@router.get("/")
async def read_all_todos(pagination: dict[str, int] = Depends(pagination), current_user: dict = Depends(authenticate), db: AsyncSession = Depends(get_db))->list[TodoResponse]:
    skip = pagination["skip"]
    limit = pagination["limit"]
    statement = select(Todo).where(Todo.owner_id == current_user["id"]).order_by(Todo.id).offset(skip).limit(limit)
    result = await db.execute(statement)
    todos = result.scalars().all()
    return todos

# model_dump() converts a Pydantic model into a dictionary.
# ** unpacks that dictionary into keyword arguments for TodoResponse.
@router.post("/",status_code=status.HTTP_201_CREATED)
async def create_todo(todo:TodoCreate, current_user: dict = Depends(authenticate), db: AsyncSession = Depends(get_db))->TodoResponse:
    new_todo = Todo(
        owner_id = current_user["id"],
        **todo.model_dump()
    )
    db.add(new_todo)
    await db.commit()
    await db.refresh(new_todo)
    return new_todo

@router.delete("/{todo_id}")
async def delete_todo(todo_id:int, current_user: dict = Depends(authenticate))->dict:
    for index, todo in enumerate(todo_db):
        if todo.id == todo_id and todo.owner_id == current_user["id"]:
            todo_db.pop(index)
            return {"message":"Todo deleted successfully"}
    
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail={"message":"Todo not found"}
    )

@router.put("/{todo_id}")
async def update_todo(todo:TodoCreate,todo_id:int, current_user: dict = Depends(authenticate))->dict:
    for index, existing_todo in enumerate(todo_db):
        if existing_todo.id == todo_id and existing_todo.owner_id == current_user["id"]:
            updated_todo = TodoResponse(id=existing_todo.id, owner_id= current_user["id"],**todo.model_dump())
            todo_db[index] = updated_todo
            return {"message":"Todo updated successfully"}
    
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail={"message":"Todo not found"}
    )

@router.patch("/{todo_id}")
async def update_status_todo(todo_id:int, current_user: dict = Depends(authenticate))->dict:
    for index, existing_todo in enumerate(todo_db):
        if existing_todo.id == todo_id and existing_todo.owner_id == current_user["id"]:
            existing_todo.completed = not existing_todo.completed
            return {"message":"Todo status updated successfully"}
    
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail={"message":"Todo not found"}
    )
    
# No try/except needed: FastAPI wraps every route and catches HTTPException
# at the framework level, converting status_code + detail into a JSON error response.    
@router.get("/{todo_id}")
async def read_todo(todo_id:int, current_user: dict = Depends(authenticate),  db: AsyncSession = Depends(get_db))->TodoResponse:
        statement = select(Todo).where(Todo.owner_id == current_user["id"],Todo.id == todo_id)
        result = await db.execute(statement)
        todo = result.scalar_one_or_none()
        if todo is None:
            raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={"message":"Todo not found"}
        )
        return todo

