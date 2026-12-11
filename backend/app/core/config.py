from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    app_name: str = "LTROI Studio"

    app_version: str = "0.1.0"

    debug: bool = True

    # this one was newly added 
    database_url: str

    cors_origins: list[str] = [
        "http://localhost:5173"
    ]

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )




settings = Settings()



# from app.core.config import settings

# print(settings.APP_NAME)      # "LTROI Studio"
# print(settings.DEBUG)         # True (automatically converted from string to bool!)
# print(settings.DATABASE_URL)  # "postgresql+asyncpg://postgres:..."
