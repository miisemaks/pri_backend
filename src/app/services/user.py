import uuid

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import ConflictError, NotFoundError
from app.core.security import get_password_hash
from app.models.user import User
from app.repositories.user import UserRepository
from app.schemas.user import UserCreate

class UserService:
    def __init__(self, session: AsyncSession):
        self.session = session
        self.repo = UserRepository(session)

    async def register(self, data: UserCreate) -> User:
        if await self.repo.exists_by_email_or_phone(data.email, data.phone):
            raise ConflictError("User with such email or phone already exists")

        user = User(
            email=data.email,
            phone=data.phone,
            full_name=data.full_name,
            hashed_password=get_password_hash(data.password),
        )
        await self.repo.add(user)
        await self.session.commit()
        await self.session.refresh(user)
        return user
    
    async def get_by_id(self, user_id: uuid.UUID) -> User:
        user = await self.repo.get_by_id(user_id)
        if not user:
            raise NotFoundError(f"User with id={user_id} not found")
        return user

    async def get_by_email(self, email: str) -> User:
        user = await self.repo.get_by_email(email)
        if not user:
            raise NotFoundError(f"User with email={email} not found")
        return user

    async def get_by_phone(self, phone: str) -> User:
        user = await self.repo.get_by_phone(phone)
        if not user:
            raise NotFoundError(f"User with phone={phone} not found")
        return user