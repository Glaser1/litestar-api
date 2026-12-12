from advanced_alchemy.extensions.litestar import (
    AsyncSessionConfig,
    SQLAlchemyAsyncConfig,
    SQLAlchemyPlugin,
)

from src.config import config

session_config = AsyncSessionConfig(expire_on_commit=False)
alchemy_config = SQLAlchemyAsyncConfig(
    connection_string=config.db.async_url.render_as_string(hide_password=False),
    before_send_handler="autocommit",
    session_config=session_config,
)
alchemy = SQLAlchemyPlugin(config=alchemy_config)
