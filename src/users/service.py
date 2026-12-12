from advanced_alchemy.extensions.litestar import repository, service

from src.users.models import User


class UsersService(service.SQLAlchemyAsyncRepositoryService[User]):
    """User service."""

    class Repo(repository.SQLAlchemyAsyncRepository[User]):
        """User repository."""

        model_type = User

    repository_type = Repo
