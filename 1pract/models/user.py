from pydantic import BaseModel, EmailStr, ConfigDict, Field, field_validator


class UserCreate(BaseModel):
    username: str = Field(min_length=4, max_length=20)
    password: str
    email: EmailStr

    @field_validator("password")
    def validate_password(cls, value: str):
        if len(value) < 8:
            raise ValueError("Пароль слишком короткий минимальная длина от 8 символов")
        elif len(value) > 16:
            raise ValueError("Пароль слишком длинный максимальная длина 16 символов")
        elif not any(c.isupper() for c in value):
            raise ValueError("Пароль должен содержать хотя бы одну заглавную букву")
        elif not any(c.isdigit() for c in value):
            raise ValueError("Пароль должен содержать хотя бы одну цифру")
        else:
            return value


class UserCreds(BaseModel):
    login: str | EmailStr
    password: str


class UserRead(UserCreate):
    id: int

    model_config = ConfigDict(from_attributes=True)
