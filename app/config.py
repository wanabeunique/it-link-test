from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_url: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/cars"
    page_size: int = 10

    model_config = {"env_prefix": "CAR_", "env_file": ".env", "extra": "ignore"}


settings = Settings()
