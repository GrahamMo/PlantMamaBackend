from datetime import datetime
from typing import Optional
from beanie import Document, Indexed
from pydantic import BaseModel, Field

# 1. The Database Model
class WateringEvent(Document):
    plant_id: Optional[Indexed(str)] = None  
    type: Indexed(str)  # "watering", "system", "health", etc.
    
    # Watering specific fields
    volume: Optional[int] = None
    reason: Optional[str] = None
    
    # System & Health fields
    msg: Optional[str] = None
    issue: Optional[str] = None
    severity: Optional[str] = None
    
    # Harvest fields
    status: Optional[str] = None
    est_yield: Optional[str] = None
    
    timestamp: Indexed(datetime) = Field(default_factory=datetime.utcnow)

    class Settings:
        name = "events"

class WaterEventCreate(BaseModel):
    plant_id: str
    volume: int
    reason: str

class PlantIdentifyRequest(BaseModel):
    image: str  # base64 encoded image string
    location: tuple[float, float, float]  # (x, y, z) coordinates from the hardware
    owner_id: str  # To associate the plant with a user