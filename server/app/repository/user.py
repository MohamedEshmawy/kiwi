from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app import models

class UserRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_email(self, email: str) -> models.User | None:
        result = await self.session.execute(select(models.User).where(models.User.email == email))
        return result.scalar_one_or_none()

    async def get_by_id(self, user_id: str) -> models.User | None:
        result = await self.session.execute(select(models.User).where(models.User.id == user_id))
        return result.scalar_one_or_none()
