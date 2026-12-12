from litestar.dto.config import DTOConfig
from litestar.plugins.sqlalchemy import SQLAlchemyDTO

from src.users.models import User


class UserCreateDTO(SQLAlchemyDTO[User]):
    config = DTOConfig(exclude={"id", "created_at", "updated_at"})


class UserReadDTO(SQLAlchemyDTO[User]):
    config = DTOConfig()


class UserUpdateDTO(SQLAlchemyDTO[User]):
    config = DTOConfig(exclude={"id", "created_at", "updated_at"}, partial=True)
