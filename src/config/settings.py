from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    IMAGE_DIR: str
    SIMILARITY_THRESHOLD: float
    MODEL_NAME: str
    DRY_RUN: bool

    class Config:
        env_file = ".env"

settings = Settings()
