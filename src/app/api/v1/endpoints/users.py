import uuid

from fastapi import APIRouter, status

from app.api.v1.deps import UserServiceDep
from app.schemas.user import UserCreate, UserRead

router = APIRouter()

@router.post(
    '/register',
    response_model=UserRead,
    status_code=status.HTTP_201_CREATED,
    summary="Регистрация пользователя"
)
async def register_user(payload: UserCreate, service: UserServiceDep) -> UserRead:
    user = await service.register(payload)
    return UserRead.model_validate(user)

@router.get("/id/{user_id}", response_model=UserRead, summary="Получить пользователя по ID")
async def get_user_by_id(user_id: uuid.UUID, service: UserServiceDep) -> UserRead:
    user = await service.get_by_id(user_id)
    return UserRead.model_validate(user)

@router.get("/email/{email}", response_model=UserRead, summary="Получить пользователя по email")
async def get_user_by_email(email: str, service: UserServiceDep) -> UserRead:
    user = await service.get_by_email(email)
    return UserRead.model_validate(user)

@router.get("/phone/{phone}", response_model=UserRead, summary="Получить пользователя по телефону")
async def get_user_by_phone(phone: str, service: UserServiceDep) -> UserRead:
    user = await service.get_by_phone(phone)
    return UserRead.model_validate(user)