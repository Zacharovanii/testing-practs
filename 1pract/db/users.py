from .base import Base
from typing import Annotated
from sqlalchemy.orm import mapped_column, Mapped

primary_key = Annotated[int, mapped_column(primary_key=True, autoincrement=True)]
unique_str = Annotated[str, mapped_column(unique=True)]


class UserORM(Base):
    __tablename__ = "users"

    id: Mapped[primary_key]
    username: Mapped[unique_str]
    password: Mapped[str]
    email: Mapped[unique_str]
