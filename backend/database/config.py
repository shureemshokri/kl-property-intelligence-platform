# import os

# from dotenv import load_dotenv

# load_dotenv()


# class Settings:
#     DB_USER = os.getenv("POSTGRES_USER")
#     DB_PASSWORD = os.getenv("POSTGRES_PASSWORD")
#     DB_HOST = os.getenv("POSTGRES_HOST")
#     DB_PORT = os.getenv("POSTGRES_PORT")
#     DB_NAME = os.getenv("POSTGRES_DB")


# settings = Settings()

# -- change to use pydantic and change database url to be strings, to ease work later
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
    )

    DB_USER: str = Field(alias="POSTGRES_USER")
    DB_PASSWORD: str = Field(alias="POSTGRES_PASSWORD")
    DB_HOST: str = Field(alias="POSTGRES_HOST")
    DB_PORT: int = Field(alias="POSTGRES_PORT")
    DB_NAME: str = Field(alias="POSTGRES_DB")


settings = Settings()

DATABASE_URL = (
    f"postgresql+psycopg://"
    f"{settings.DB_USER}:"
    f"{settings.DB_PASSWORD}@"
    f"{settings.DB_HOST}:"
    f"{settings.DB_PORT}/"
    f"{settings.DB_NAME}"
)
