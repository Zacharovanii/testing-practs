from fastapi import APIRouter, status, Response, Request

from api_response import APIResponse
from core import get_settings
from dependencies import USER_SERVICE
from models import UserRead, UserCreate, UserCreds
from models.response import APIResponseModel

settings = get_settings()
router = APIRouter(
    prefix="/users",
    tags=["Users"],
    responses={
        status.HTTP_422_UNPROCESSABLE_CONTENT: {
            "model": APIResponseModel[None],
            "description": "Validation error",
        },
    },
)

USER_RESPONSE_MODEL = APIResponseModel[UserRead]


@router.post(
    "/create",
    response_model=USER_RESPONSE_MODEL,
    status_code=status.HTTP_201_CREATED,
    responses={
        status.HTTP_409_CONFLICT: {
            "model": APIResponseModel[None],
            "description": "User already exists",
        },
    },
)
async def create_user(
    user_in: UserCreate, service: USER_SERVICE, request: Request
) -> Response:
    user = await service.create_user(user_in)
    return APIResponse.ok(
        data=user, request=request, status_code=status.HTTP_201_CREATED
    )


@router.post(
    "/verify",
    response_model=USER_RESPONSE_MODEL,
    status_code=status.HTTP_200_OK,
    responses={
        status.HTTP_404_NOT_FOUND: {
            "model": APIResponseModel[None],
            "description": "User with such username or email does not exists",
        },
        status.HTTP_401_UNAUTHORIZED: {
            "model": APIResponseModel[None],
            "description": "Wrong password",
        },
    },
)
async def verify_user(
    user_creds: UserCreds, service: USER_SERVICE, request: Request
) -> Response:
    user = await service.verify_user(
        username_or_email=user_creds.login, password=user_creds.password
    )
    return APIResponse.ok(data=user, request=request, status_code=status.HTTP_200_OK)


@router.get(
    "/{user_id}",
    response_model=USER_RESPONSE_MODEL,
    responses={
        status.HTTP_404_NOT_FOUND: {
            "model": APIResponseModel[None],
            "description": "User with this id not found",
        },
    },
)
async def get_user_by_id(
    user_id: int, service: USER_SERVICE, request: Request
) -> Response:
    user = await service.get_by_id(user_id)
    return APIResponse.ok(data=user, request=request, status_code=status.HTTP_200_OK)
