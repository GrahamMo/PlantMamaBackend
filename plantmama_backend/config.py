"""Config for static settings"""

import logging
from pydantic_settings import BaseSettings, SettingsConfigDict
from plantmama_backend.api_keys import PLANT_ID_API_KEY

class Settings(BaseSettings):
    app_name: str = "PlantMama Backend"
    logging_level: int = logging.INFO

    # MongoDB Settings
    # TODO: FOR NOW localhost for homebrew setup
    mongodb_url: str = "mongodb://localhost:27017"
    database_name: str = "plantmama_db"

    # Plant.id settings
    plant_id_api_key: str = PLANT_ID_API_KEY
    plant_id_base_url: str = "https://plant.id/api/v3"
    plant_id_timeout_seconds: float = 20.0

    model_config = SettingsConfigDict(
        env_file=".env", 
        env_file_encoding="utf-8",
        extra="ignore"
    )

    def reset_settings(self, settings_copy: "Settings") -> None:
        self.__dict__.update(settings_copy.__dict__)


settings = Settings()