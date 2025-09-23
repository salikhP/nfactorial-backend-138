from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import BaseModel, PostgresDsn

class RuntimeConfig(BaseModel):
    host: str = "0.0.0.0"
    port: int = 8000

class ApiConfig(BaseModel):
    prefix: str = "/api"

class DatabaseConfig(BaseModel):
    url: PostgresDsn
    echo: bool = False
    echo_pool: bool = False,
    max_overflow: int = 10,
    pool_size: int = 5,

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=(".env.template", ".env"),
        case_sensitive=False,
        env_file_encoding="utf-8",
        case_nested_delimeter="__",
        env_prefix="FASTAPI_CONF__"
    )
    runtime: RuntimeConfig = RuntimeConfig()
    api: ApiConfig = ApiConfig()
    database: DatabaseConfig

settings = Settings()
