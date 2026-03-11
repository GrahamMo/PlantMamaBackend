from fastapi import APIRouter, HTTPException, status
from plantmama_backend.models.plant import Plant, PlantCreate, PlantUpdate
from datetime import datetime, timezone
from typing import List

router = APIRouter()

# --- Create ---
@router.post("/", response_model=Plant, status_code=status.HTTP_201_CREATED)
async def add_plant(plant_in: PlantCreate):
    new_plant = Plant(**plant_in.model_dump())
    await new_plant.insert()
    return new_plant

# --- Read ---
@router.get("/{id}", response_model=Plant)
async def read_plant_state(id: str):
    plant = await Plant.get(id)
    if not plant:
        raise HTTPException(status_code=404, detail="Plant not found")
    return plant

# --- Update ---
@router.patch("/{id}", response_model=Plant)
async def update_plant_state(id: str, update_data: PlantUpdate):
    plant = await Plant.get(id)
    if not plant:
        raise HTTPException(status_code=404, detail="Plant not found")
    
    # Grab only the fields the user actually sent
    update_dict = update_data.model_dump(exclude_unset=True)
    
    if update_dict:
        # Update the timestamp
        update_dict["last_updated"] = datetime.now(timezone.utc)
        
        await plant.set(update_dict)
    
    return plant

# --- List (Bad Pagination) ---
@router.get("/", response_model=List[Plant])
async def list_plants():
    return await Plant.find_all().to_list()