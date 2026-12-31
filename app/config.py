from pydantic import SecretStr
from pydantic_settings import BaseSettings , SettingsConfigDict





class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file= '.env',
        env_file_encoding= 'utf-8',
	extra= "ignore"
    )
    APP_NAME: str = "Jobbermann"
    
    SECRET_KEY: SecretStr
    DATABASE_URL: str
    
    ALGORITHM: str = 'HS256'
    ACCESS_TOKEN_EXPIRES_MINUTES: int = 30

settings = Settings()
