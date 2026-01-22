"""Config for static settings"""

import logging
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "PlantMama Backend"
    logging_level: int = logging.INFO

    # MongoDB Settings
    # TODO: FOR NOW localhost for homebrew setup
    mongodb_url: str = "mongodb://localhost:27017"
    database_name: str = "plantmama_db"

    model_config = SettingsConfigDict(
        env_file=".env", 
        env_file_encoding="utf-8",
        extra="ignore"
    )

    def reset_settings(self, settings_copy: "Settings") -> None:
        self.__dict__.update(settings_copy.__dict__)


settings = Settings()