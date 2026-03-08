from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = "sqlite:///./database.db"
    DEBUG: bool = True
    CLERK_SECRET_KEY: str = ""

    class Config:
        env_file = ".env"

settings = Settings()
