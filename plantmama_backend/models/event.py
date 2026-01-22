from datetime import datetime
from typing import Optional
from beanie import Document, Indexed
from pydantic import Field

class Event(Document):
    # The 'Indexed' wrapper goes directly on the type definition here
    plant_id: Optional[Indexed(str)] = None  
    type: Indexed(str)  
    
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