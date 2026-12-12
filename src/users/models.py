from pydantic.alias_generators import to_snake
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, declared_attr
from advanced_alchemy.extensions.litestar import base



class User(base.BigIntAuditBase):
    """User model with auto-incrementing ID and audit fields."""

    @declared_attr.directive
    def __tablename__(cls) -> str:
        return f"{to_snake(cls.__name__)}s"

    name: Mapped[str] = mapped_column(String(70))
    surname: Mapped[str] = mapped_column(String(120))
