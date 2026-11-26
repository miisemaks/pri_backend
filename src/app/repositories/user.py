from sqlalchemy import or_, select
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional

from app.models.user import User
from app.repositories.base import BaseRepository

class UserRepository(BaseRepository[User]):
    model = User

    async def get_by_email(self, email: str) -> Optional[User]:
        result = await self.session.execute(select(User).where(User.email == email))
        return result.scalar_one_or_none()
    
    async def get_by_phone(self, phone: str) -> Optional[User]:
        result = await self.session.execute(select(User).where(User.phone == phone))
        return result.scalar_one_or_none()
    
    async def exists_by_email_or_phone(self, email: str, phone: Optional[str]) -> bool:
        conditions = [User.email == email]
        if phone:
            conditions.append(User.phone == phone)
        result = await self.session.execute(select(User.id).where(or_(*conditions)).limit(1))
        return result.scalar_one_or_none() is not None