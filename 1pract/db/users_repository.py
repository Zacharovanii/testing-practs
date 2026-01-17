from .users import UserORM
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, or_
from models import UserCreate, UserRead


class UsersRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, user_in: UserCreate) -> UserRead:
        new_user = UserORM(**user_in.model_dump())
        self.session.add(new_user)
        await self.session.commit()
        await self.session.refresh(new_user)
        return UserRead.model_validate(new_user)

    async def get(self, user_id: int) -> UserRead | None:
        stmt = select(UserORM).filter(UserORM.id == user_id)
        result = await self.session.scalars(stmt)
        user = result.one_or_none()
        if user:
            return UserRead.model_validate(user)
        return None

    async def get_by_username_or_email(
        self, username: str, email: str
    ) -> UserORM | None:
        stmt = select(UserORM).where(
            or_(UserORM.username == username, UserORM.email == email)
        )
        result = await self.session.scalars(stmt)
        return result.first()
