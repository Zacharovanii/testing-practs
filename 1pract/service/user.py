from db.users_repository import UsersRepository
from exceptions import UserAlreadyExistsError, UserNotFoundError
from models import UserCreate, UserRead


class UserService:
    def __init__(self, user_repo: UsersRepository):
        self.user_repo = user_repo

    async def create_user(self, user_in: UserCreate) -> UserRead:
        email = str(user_in.email)
        existing_user = await self.user_repo.get_by_username_or_email(
            username=user_in.username, email=email
        )
        if existing_user:
            if existing_user.username == user_in.username:
                raise UserAlreadyExistsError("username")
            if existing_user.email == email:
                raise UserAlreadyExistsError("email")

        user = await self.user_repo.create(user_in)
        return user

    async def get_by_id(self, user_id: int) -> UserRead | None:
        user = await self.user_repo.get(user_id)
        if user is None:
            raise UserNotFoundError(user_id)
        return user
