from typing import Annotated

import msgspec
from litestar.dto.config import DTOConfig
from litestar.plugins.sqlalchemy import SQLAlchemyDTO

from src.users.models import User

Name = Annotated[str, msgspec.Meta(min_length=1, max_length=70)]
Surname = Annotated[str, msgspec.Meta(min_length=1, max_length=120)]
Password = Annotated[str, msgspec.Meta(min_length=1, max_length=72, extra_json_schema={"writeOnly": True})]


def validate_password(password: str | msgspec.UnsetType) -> None:
    if password is not msgspec.UNSET and len(password.encode("utf-8")) > 72:
        raise ValueError("Password must not exceed 72 UTF-8 bytes")


class UserCreate(msgspec.Struct, forbid_unknown_fields=True):
    name: Name
    surname: Surname
    password: Password

    def __post_init__(self) -> None:
        validate_password(self.password)


class UserUpdate(msgspec.Struct, forbid_unknown_fields=True):
    name: Name | msgspec.UnsetType = msgspec.UNSET
    surname: Surname | msgspec.UnsetType = msgspec.UNSET
    password: Password | msgspec.UnsetType = msgspec.UNSET

    def __post_init__(self) -> None:
        validate_password(self.password)


class UserReadDTO(SQLAlchemyDTO[User]):
    config = DTOConfig(exclude={"password_hash"})
