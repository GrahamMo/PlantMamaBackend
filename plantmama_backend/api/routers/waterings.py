from fastapi import APIRouter, HTTPException
from plantmama_backend.models.plant import Plant
from plantmama_backend.models.watering import WateringEvent, WaterEventCreate
from datetime import datetime

router = APIRouter()

# 1. Pre-watering check (Controller: Check if plant needs water)
@router.get("/{id}/watering")
async def check_watering_status(id: str):
    plant = await Plant.get(id)
    if not plant:
        raise HTTPException(status_code=404, detail="Plant not found")
    
    # Example Logic: If this was a real sensor check, 
    # you'd compare current moisture vs min_moisture.
    # For now, we return the settings the controller needs.
    return {
        "plant_id": id,
        "should_water": True,
        "min_moisture_threshold": plant.min_moisture,
        "target_schedule": plant.schedule
    }

# 2. Log a water event (Controller: Report after watering)
@router.post("/events/watering", response_model=WateringEvent)
async def log_watering_event(event_in: WaterEventCreate):
    # Verify plant exists
    plant = await Plant.get(event_in.plant_id)
    if not plant:
        raise HTTPException(status_code=404, detail="Plant not found")
    
    # Create and save the event
    new_event = WateringEvent(**event_in.model_dump())
    await new_event.insert()
    
    # Update the plant's 'last_watered' timestamp
    await plant.set({"last_watered": datetime.utcnow()})
    
    return new_event