from fastapi import APIRouter

from core import get_settings
from .user_router import router as user_router

v1_router = APIRouter(prefix=get_settings().api.v1.prefix, tags=["V1"])
v1_router.include_router(user_router)
