from typing import Sequence

from advanced_alchemy.extensions.litestar import providers
from litestar import Controller, delete, get, patch, post, status_codes
from litestar.params import Parameter

from src.users.dto import UserCreateDTO, UserReadDTO, UserUpdateDTO
from src.users.models import User
from src.users.service import UsersService


class UserController(Controller):
    """user_id CRUD endpoints."""

    path = "/users"
    tags = ["Users"]

    dependencies = providers.create_service_dependencies(
        UsersService,
        "users_service",
    )

    @get(path="/", status_code=status_codes.HTTP_200_OK, return_dto=UserReadDTO)
    async def list_users(
        self,
        users_service: UsersService,
    ) -> Sequence[User]:
        """List all users."""
        return await users_service.get_many()

    @post(
        path="/",
        dto=UserCreateDTO,
        return_dto=UserReadDTO,
    )
    async def create_author(
        self,
        users_service: UsersService,
        data: User,
    ) -> User:
        """Create a new user."""
        return await users_service.create(data)

    @get(path="/{user_id:int}", return_dto=UserReadDTO)
    async def get_user(
        self,
        users_service: UsersService,
        user_id: int = Parameter(
            title="User ID",
            description="The user to retrieve.",
        ),
    ) -> User:
        """Get an existing user."""
        return await users_service.get(user_id)

    @patch(path="/{user_id:int}", status_code=status_codes.HTTP_200_OK, dto=UserUpdateDTO, return_dto=UserReadDTO)
    async def update_author(
        self,
        users_service: UsersService,
        data: User,
        user_id: int = Parameter(
            title="User ID",
            description="The user to update.",
        ),
    ) -> User:
        """Update an author."""
        return await users_service.update(data, item_id=user_id, auto_commit=True)

    @delete(path="/{user_id:int}", status_code=status_codes.HTTP_204_NO_CONTENT)
    async def delete_author(
        self,
        users_service: UsersService,
        user_id: int = Parameter(
            title="User ID",
            description="The user to delete.",
        ),
    ) -> None:
        """Delete an user from the system."""
        await users_service.delete(user_id)
