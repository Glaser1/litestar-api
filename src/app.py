from litestar import Litestar
from litestar_granian import GranianPlugin

from src.db import alchemy
from src.users.controllers import UserController


app = Litestar(
    route_handlers=[UserController],
    plugins=[
        alchemy,
        GranianPlugin(),
    ],
)
