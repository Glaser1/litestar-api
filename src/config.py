from pathlib import Path

from pydantic import BaseModel, Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy.engine import URL

BASE_DIR = Path(__file__).resolve().parent.parent


class SQLAlchemyConfig(BaseModel):
    poolsize: int = 20
    max_overflow: int = 5
    echo: bool = False


class PostgresConfig(BaseModel):
    host: str = Field(default="localhost")
    port: int = Field(default=5432)
    user: str = Field(default="user")
    password: SecretStr = Field(default=SecretStr("password"))
    name: str = Field(default="db_name")


class DatabaseConfig(BaseModel):
    pg: PostgresConfig = PostgresConfig()
    sqla: SQLAlchemyConfig = SQLAlchemyConfig()

    @property
    def async_url(self) -> URL:
        return URL.create(
            drivername="postgresql+asyncpg",
            username=self.pg.user,
            password=self.pg.password.get_secret_value(),
            host=self.pg.host,
            port=self.pg.port,
            database=self.pg.name,
        )


class AppConfig(BaseModel):
    host: str = "0.0.0.0"
    port: int = 8000
    base_url: str | None = None


class Config(BaseSettings):
    db: DatabaseConfig = DatabaseConfig()
    app: AppConfig = AppConfig()

    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
        env_nested_delimiter="__",
    )


config = Config()
