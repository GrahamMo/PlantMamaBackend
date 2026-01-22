from fastapi import APIRouter, Query
from typing import List, Optional
from plantmama_backend.models.event import Event

router = APIRouter()

# 1. Hardware Faults
@router.post("/system")
async def log_system_event(event: Event):
    event.type = "system"
    await event.insert()
    return {"status": "logged", "id": str(event.id)}

# 2. Biology Updates
@router.post("/health")
async def log_health_event(event: Event):
    event.type = "health"
    await event.insert()
    return {"status": "logged", "id": str(event.id)}

# 3. Notify Harvest
@router.post("/harvest")
async def log_harvest_event(event: Event):
    event.type = "harvest"
    await event.insert()
    return {"status": "logged", "id": str(event.id)}

# 4. Fetch Historical Logs (Query: ?plant_id=p1&limit=10)
@router.get("/", response_model=List[Event])
async def get_events(
    plant_id: Optional[str] = None,
    limit: int = Query(default=10, le=100)
):
    query = {}
    if plant_id:
        query["plant_id"] = plant_id
        
    return await Event.find(query).sort("-timestamp").limit(limit).to_list()