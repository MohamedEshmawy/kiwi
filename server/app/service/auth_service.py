from sqlalchemy.ext.asyncio import AsyncSession
from app.repository.user import UserRepository
from app.service.token_service import TokenService
from app import models

class AuthService:
    def __init__(self, session: AsyncSession):
        self.repo = UserRepository(session)
        self.token_service = TokenService()

    async def authenticate_user(self, email: str, password: str) -> dict | None:
        user = await self.repo.get_by_email(email)
        if not user:
            return None
        if user.password != password:
            return None
        
        # Generate token
        access_token = self.token_service.create_access_token(
            data={"sub": user.email, "role": user.role, "id": user.id}
        )
        return {"user": user, "access_token": access_token}

    async def get_user_by_email(self, email: str) -> models.User | None:
        return await self.repo.get_by_email(email)
