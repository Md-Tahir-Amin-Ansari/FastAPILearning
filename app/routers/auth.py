from app.schemas.auth import UserCreate, UserResponse, Token
from app.excpetions.exceptions import DUPLICATE_CREDENTIAL_EXCEPTION,CREDENTIALS_EXCEPTION
from fastapi import APIRouter, Depends, status
from app.core.core import hash_password, verify_password, create_access_token, decode_access_token
from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer
from app.dependencies.auth import authenticate
import app.database.db as db

router = APIRouter(prefix='/auth', tags=['Auth'])
# Reads the token from the "Authorization: Bearer <token>" header
# and returns 401 if it is missing. It does NOT verify the token;
# decode_access_token does that.
# tokenUrl is only used by the /docs "Authorize" button,
# to know where to send the username and password.

@router.post('/register',status_code=status.HTTP_201_CREATED)
async def register(user: UserCreate)->UserResponse:
    if any(
        existing["username"] == user.username or existing["email"] == user.email
        for existing in db.user_db
    ): raise DUPLICATE_CREDENTIAL_EXCEPTION
    hashed_password = hash_password(user.password)
    user_instance = {
        "id" : db.next_user_id,
        "username" : user.username,
        "email" : user.email,
        "password" : hashed_password
    }
    db.user_db.append(user_instance)
    db.next_user_id+=1
    return user_instance


@router.post('/login')
async def login(form_data: OAuth2PasswordRequestForm = Depends(OAuth2PasswordRequestForm)):
    #1. Find user by username
    user = next((userInDB for userInDB in db.user_db if userInDB["username"] == form_data.username), None)
    #2. Check user exists & password matches
    if not user or not verify_password(form_data.password, user["password"]):
        raise CREDENTIALS_EXCEPTION
    access_token = create_access_token(data={
        "sub":user["username"]
    })
    return {
        "access_token":access_token,
        "token_type":"bearer"
    }




@router.get('/me',response_model=UserResponse )
async def me(current_user: dict= Depends(authenticate)):
    return current_user
    

