from pydantic import BaseModel, EmailStr, ConfigDict


class UserCreate(BaseModel):
    username: str
    password: str
    email: EmailStr


class UserCreds(BaseModel):
    login: str | EmailStr
    password: str


class UserRead(UserCreate):
    id: int

    model_config = ConfigDict(from_attributes=True)
