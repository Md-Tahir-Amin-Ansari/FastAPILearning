# exceptions.py
from fastapi import HTTPException, status

CREDENTIALS_EXCEPTION = HTTPException(
    status_code=status.HTTP_401_UNAUTHORIZED,
    detail="Could not validate credentials",
    headers={"WWW-Authenticate": "Bearer"},
)

DUPLICATE_CREDENTIAL_EXCEPTION = HTTPException(
    status_code=status.HTTP_400_UNAUTHORIZED,
    detail="Username or email already registered",
    headers={"WWW-Authenticate": "Bearer"},
)