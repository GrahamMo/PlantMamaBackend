from datetime import datetime
from typing import Optional
from beanie import Document
from pydantic import BaseModel, Field

# 1. The Database Model (Beanie Document)
class Plant(Document):
    type: str
    location: str
    min_moisture: int = 30
    schedule: str = "08:00"
    health_status: str = "100"
    last_updated: datetime = Field(default_factory=datetime.utcnow)
    last_watered: Optional[datetime] = None

    class Settings:
        name = "plants"

# 2. Schema for adding a new plant (POST /plants)
class PlantCreate(BaseModel):
    type: str
    location: str
    min_moisture: int = 30

# 3. Schema for updating state/schedule (GET /plants/{id} update)
class PlantUpdate(BaseModel):
    schedule: Optional[str] = None
    health_status: Optional[str] = None