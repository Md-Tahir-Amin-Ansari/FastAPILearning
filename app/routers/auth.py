from app.schemas.auth import UserCreate, UserResponse, Token
from app.excpetions.exceptions import DUPLICATE_CREDENTIAL_EXCEPTION,CREDENTIALS_EXCEPTION
from fastapi import APIRouter, Depends, status
from app.core.core import hash_password, verify_password, create_access_token, decode_access_token
from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer

router = APIRouter(prefix='/auth', tags=['Auth'])
# Reads the token from the "Authorization: Bearer <token>" header
# and returns 401 if it is missing. It does NOT verify the token;
# decode_access_token does that.
# tokenUrl is only used by the /docs "Authorize" button,
# to know where to send the username and password.
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

user_db: list[dict] = []
next_user_id: int =1

@router.post('/register',status_code=status.HTTP_201_CREATED)
async def register(user: UserCreate)->UserResponse:
    global next_user_id
    if any(
        existing["username"] == user.username or existing["email"] == user.email
        for existing in user_db
    ): raise DUPLICATE_CREDENTIAL_EXCEPTION
    hashed_password = hash_password(user.password)
    user_instance = {
        "id" : next_user_id,
        "username" : user.username,
        "email" : user.email,
        "password" : hashed_password
    }
    user_db.append(user_instance)
    next_user_id+=1
    return user_instance


@router.post('/login')
async def login(form_data: OAuth2PasswordRequestForm = Depends(OAuth2PasswordRequestForm)):
    #1. Find user by username
    user = next((userInDB for userInDB in user_db if userInDB["username"] == form_data.username), None)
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


async def get_current_user(token: str = Depends(oauth2_scheme)) -> dict:
    payload =  decode_access_token(token)
    username: str | None = payload.get('sub')
    if username is None:
        raise CREDENTIALS_EXCEPTION
    user = next((userInDB for userInDB in user_db if userInDB["username"] == username), None)
    if user is None:
        raise CREDENTIALS_EXCEPTION
    return user


@router.get('/me',response_model=UserResponse )
async def me(current_user: dict= Depends(get_current_user)):
    return current_user
    

