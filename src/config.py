
from functools import lru_cache

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class CoreSettings(BaseSettings):
    """
        Application settings loaded from .env
    """

    model_config = SettingsConfigDict(env_file=".env",
                                      env_file_encoding="utf-8",
                                      case_sensitive=False,
                                      extra="ignore")

    NAME: str = "Telegram Vacancy Scraper"
    VERSION: str = "1.0.0"
    ROOT_PATH: str = "/api"

    API_ID: SecretStr
    API_HASH: SecretStr

    LOG_LEVEL: str = "INFO"

@lru_cache
def get_settings() -> CoreSettings:
    return CoreSettings()

settings = get_settings()