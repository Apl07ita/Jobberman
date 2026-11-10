from pydantic import SecretStr
from pydantic_settings import BaseSettings , SettingsConfigDict
from functools import lru_cache




class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file= '.env',
        env_file_encoding= 'utf-8'
    )
    APP_NAME: str = "Jobbermann"

    DATABASE_URL: str
    SECRET_KEY: SecretStr
    ALGORITHM: str = 'HS256'
    ACCESS_TOKEN_EXPIRES_MINUTES: int = 30

settings = Settings()