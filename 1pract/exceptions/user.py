from .base import AppException
from fastapi import status


class UserAlreadyExistsError(AppException):
    status_code = status.HTTP_409_CONFLICT
    code = "USER_ALREADY_EXISTS"

    def __init__(self, field: str):
        self.field = field
        self.message = f"User with this {field} already exists"


class UserNotFoundError(AppException):
    status_code = status.HTTP_404_NOT_FOUND
    code = "USER_NOT_FOUND"

    def __init__(self, user_id: int):
        self.user_id = user_id
        self.message = f"No user with such id: {user_id}"


class UserNotExistsError(AppException):
    status_code = status.HTTP_404_NOT_FOUND
    code = "USER_NOT_EXISTS"
    message = "User with this username or email does not exists"


class UserNotVerified(AppException):
    status_code = status.HTTP_401_UNAUTHORIZED
    code = "USER_NOT_VERIFIED"
    message = "Wrong password for user"
