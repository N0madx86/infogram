from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict


BASE_DIR = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    APP_NAME: str = "infoGram"
    TIMEZONE: str = "Asia/Kolkata"
    DATABASE_URL: str = f"sqlite:///{(BASE_DIR / 'infogram.db').as_posix()}"

    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        extra="ignore"
    )


settings = Settings()