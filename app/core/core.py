from datetime import datetime, timedelta, timezone
import jwt
from app.excpetions.exceptions import CREDENTIALS_EXCEPTION
import bcrypt

SECRET_KEY = "tahir_is_the_best_pokemon_trainer"
ALGORITHM = "HS256"

def hash_password(password: str)-> str:
    password_bytes = password.encode('utf-8')
    salt = bcrypt.gensalt()
    encrypted_bytes = bcrypt.hashpw(password_bytes, salt)
    encrypted_password = encrypted_bytes.decode('utf-8')
    return encrypted_password

def verify_password(plain_password:str,hashed_password:str)->bool:
    plain_password_bytes = plain_password.encode('utf-8')
    hashed_password_bytes = hashed_password.encode('utf-8')
    result = bcrypt.checkpw(plain_password_bytes,hashed_password_bytes)
    return result

def create_access_token(data: dict, expires_delta: timedelta | None = None)->str:
    to_encode = data.copy()
    if expires_delta:
        expires = datetime.now(timezone.utc)+ expires_delta
    else:
        expires = datetime.now(timezone.utc)+ timedelta(minutes= 30)
    to_encode['exp']=expires
    token = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return token

def decode_access_token(token:str)-> dict:
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except jwt.PyJWTError:
        raise CREDENTIALS_EXCEPTION

