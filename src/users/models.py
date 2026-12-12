from advanced_alchemy.extensions.litestar import base
from pydantic.alias_generators import to_snake
from sqlalchemy import LargeBinary, String
from sqlalchemy.orm import Mapped, declared_attr, mapped_column


class User(base.BigIntAuditBase):
    """User model with auto-incrementing ID and audit fields."""

    @declared_attr.directive
    def __tablename__(cls) -> str:
        return f"{to_snake(cls.__name__)}s"

    name: Mapped[str] = mapped_column(String(70))
    surname: Mapped[str] = mapped_column(String(120))
    password_hash: Mapped[bytes | None] = mapped_column(LargeBinary)
