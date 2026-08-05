import uuid
from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.domain.interfaces.repositories import IUserRepository
from app.domain.models.user import User
from app.infrastructure.db.models.user_orm import UserORM

class UserRepository(IUserRepository):
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_by_id(self, user_id: uuid.UUID) -> Optional[User]:
        res = await self.db.execute(select(UserORM).where(UserORM.id == user_id))
        orm = res.scalars().first()
        if not orm:
            return None
        return User(id=orm.id, email=orm.email, locale=orm.locale, timezone=orm.timezone, plan_tier=orm.plan_tier)

    async def get_by_email(self, email: str) -> Optional[User]:
        res = await self.db.execute(select(UserORM).where(UserORM.email == email))
        orm = res.scalars().first()
        if not orm:
            return None
        return User(id=orm.id, email=orm.email, locale=orm.locale, timezone=orm.timezone, plan_tier=orm.plan_tier)

    async def save(self, user: User) -> User:
        orm = UserORM(id=user.id, email=user.email, locale=user.locale, timezone=user.timezone, plan_tier=user.plan_tier)
        self.db.add(orm)
        await self.db.commit()
        return user
