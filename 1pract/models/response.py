from typing import Generic, Optional, TypeVar, Dict
from pydantic import BaseModel

T = TypeVar("T")


class APIErrorModel(BaseModel):
    code: Optional[str] = None
    message: str


class APIResponseModel(BaseModel, Generic[T]):
    success: bool
    data: Optional[T] = None
    error: Optional[APIErrorModel] = None
    meta: Optional[Dict] = None
