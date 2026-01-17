from fastapi import APIRouter

from core import get_settings
from .v1 import v1_router

api_router = APIRouter(prefix=get_settings().api.prefix)
api_router.include_router(v1_router)
