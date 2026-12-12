import anyio
import bcrypt
import msgspec
from advanced_alchemy.extensions.litestar import repository, service

from src.users.dto import UserCreate, UserUpdate
from src.users.models import User


def _hash_password(password: str) -> bytes:
    return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())


class UsersService(service.SQLAlchemyAsyncRepositoryService[User]):
    """User service."""

    class Repo(repository.SQLAlchemyAsyncRepository[User]):
        """User repository."""

        model_type = User

    repository_type = Repo

    async def create_user(self, data: UserCreate) -> User:
        password_hash = await anyio.to_thread.run_sync(_hash_password, data.password)
        return await self.create({"name": data.name, "surname": data.surname, "password_hash": password_hash})

    async def update_user(self, user_id: int, data: UserUpdate) -> User:
        values = {key: value for key, value in msgspec.structs.asdict(data).items() if value is not msgspec.UNSET}
        if "password" in values:
            values["password_hash"] = await anyio.to_thread.run_sync(_hash_password, values.pop("password"))
        return await self.update(values, item_id=user_id, auto_commit=True)
