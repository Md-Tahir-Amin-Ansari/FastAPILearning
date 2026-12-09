from app.schemas.auth import UserCreate, UserResponse
from app.excpetions.exceptions import DUPLICATE_CREDENTIAL_EXCEPTION
router = APIRouter(prefix='/auth', tags=['Auth'])


user_db: list[dict] = []
next_user_id: int =1

@router.post('/register')
async def register(user: UserCreate)->UserResponse:
    if any(
        existing.username == user.username or existing.email == user.email
        for existing in user_db
    ): raise DUPLICATE_CREDENTIAL_EXCEPTION
    


@router.post('/login')
async def login():
    pass

@router.get('/me')
async def me():
    pass

