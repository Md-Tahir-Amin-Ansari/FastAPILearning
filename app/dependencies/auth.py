from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends
from app.core.core import decode_access_token
from app.excpetions.exceptions import CREDENTIALS_EXCEPTION
from app.database.db import user_db

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

async def authenticate(token: str = Depends(oauth2_scheme)) -> dict:
    payload =  decode_access_token(token)
    username: str | None = payload.get('sub')
    if username is None:
        raise CREDENTIALS_EXCEPTION
    user = next((userInDB for userInDB in user_db if userInDB["username"] == username), None)
    if user is None:
        raise CREDENTIALS_EXCEPTION
    return user
