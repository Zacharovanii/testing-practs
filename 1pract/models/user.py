from pydantic import BaseModel, EmailStr, ConfigDict


class UserCreate(BaseModel):
    username: str
    password: str
    email: EmailStr


class UserRead(UserCreate):
    id: int

    model_config = ConfigDict(from_attributes=True)
