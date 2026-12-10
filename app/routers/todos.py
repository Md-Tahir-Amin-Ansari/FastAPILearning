from fastapi import APIRouter, HTTPException, status, Depends
from app.schemas.todos import TodoBase, Tags, TodoCreate, TodoResponse, TodoUpdate
from app.dependencies.common import pagination
from app.dependencies.auth import authenticate

router = APIRouter(prefix='/todos', tags=['todos'])

todo_db: list[TodoResponse] = []
next_id: int = 1

@router.get("/")
async def read_all_todos(pagination: dict[str, int] = Depends(pagination), current_user: dict = Depends(authenticate))->list[TodoResponse]:
    skip = pagination["skip"]
    limit = pagination["limit"]
    todos_of_user = [user_todo for user_todo in todo_db if user_todo.owner_id==current_user["id"]]
    return todos_of_user[skip:skip+limit]

@router.post("/",status_code=status.HTTP_201_CREATED)
async def create_todo(todo:TodoCreate, current_user: dict = Depends(authenticate))->TodoResponse:
    global next_id
    new_todo = TodoResponse(
        id = next_id,
        owner_id = current_user["id"],
        **todo.model_dump()
    )

    next_id+=1
    todo_db.append(new_todo)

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
    
@router.get("/{todo_id}")
async def read_todo(todo_id:int, current_user: dict = Depends(authenticate))->TodoResponse:
        for index, todo in enumerate(todo_db):
            if todo.id == todo_id and todo.owner_id == current_user["id"]:
                return todo
    
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={"message":"Todo not found"}
        )