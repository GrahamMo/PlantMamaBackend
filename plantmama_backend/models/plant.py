from datetime import datetime
from typing import Optional
from beanie import Document
from pydantic import BaseModel, Field

class Disease(BaseModel):
    name: str
    confidence: float
    treatment: str

# 1. The Database Model (Beanie Document)
class Plant(Document):
    type: str
    location: tuple[float, float, float]  # Expecting a tuple like (x, y, z)
    min_moisture: int = 30
    schedule: str = "08:00"
    health_status: str = "100"
    last_updated: datetime = Field(default_factory=datetime.utcnow)
    last_watered: Optional[datetime] = None
    owner_id: str = ""
    disease: Optional[Disease] = None
    image: Optional[str] = None  # base64 string for plant image
    name: Optional[str] = None  # User-defined name for the plant

    class Settings:
        name = "plants"


# 2. Updated: Schema for adding a new plant (POST /plants)
class PlantCreate(BaseModel):
    type: str
    location: tuple[float, float, float]  # Expecting a tuple like (x, y, z)
    min_moisture: int = 30
    name: Optional[str] = None      # Allow user to name it on creation
    image: Optional[str] = None     # Allow initial image upload
    owner_id: Optional[str] = ""    # Link to a user if needed

# 3. Updated: Schema for updating state/schedule (PATCH /plants/{id})
class PlantUpdate(BaseModel):
    name: Optional[str] = None
    schedule: Optional[str] = None
    health_status: Optional[str] = None
    min_moisture: Optional[int] = None
    last_watered: Optional[datetime] = None
    disease: Optional[Disease] = None  # To update after a scan
    image: Optional[str] = None        # To update the plant photo