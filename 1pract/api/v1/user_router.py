from fastapi import APIRouter, Depends, status, HTTPException
from typing import Annotated
from sqlalchemy.ext.asyncio import AsyncSession

from core import get_settings
from db.users_repository import UsersRepository
from exceptions import UserNotFoundError, UserAlreadyExistsError
from db.helper import db_helper
from service import UserService
from models import UserRead, UserCreate

settings = get_settings()
router = APIRouter(prefix="/users", tags=["Users"])


def _get_user_repo(
    session: Annotated[AsyncSession, Depends(db_helper.session_getter)],
) -> UsersRepository:
    return UsersRepository(session)


def get_user_service(
    user_repo: Annotated[UsersRepository, Depends(_get_user_repo)],
) -> UserService:
    return UserService(user_repo)


USER_SERVICE = Annotated[UserService, Depends(get_user_service)]


@router.post("/", response_model=UserRead, status_code=status.HTTP_201_CREATED)
async def create_user(
    user_in: UserCreate,
    service: USER_SERVICE,
) -> UserRead:
    try:
        return await service.create_user(user_in)
    except UserAlreadyExistsError:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT)


@router.get("/{user_id}", response_model=UserRead)
async def get_user_by_id(
    user_id: int,
    service: USER_SERVICE,
) -> UserRead:
    try:
        return await service.get_by_id(user_id)
    except UserNotFoundError:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
