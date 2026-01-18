from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from db.helper import db_helper
from db.users_repository import UsersRepository
from service import UserService


def _get_user_repo(
    session: Annotated[AsyncSession, Depends(db_helper.session_getter)],
) -> UsersRepository:
    return UsersRepository(session)


def get_user_service(
    user_repo: Annotated[UsersRepository, Depends(_get_user_repo)],
) -> UserService:
    return UserService(user_repo)


type USER_SERVICE = Annotated[UserService, Depends(get_user_service)]
