from fastapi import APIRouter, HTTPException, status
from plantmama_backend.models.plant import Plant, PlantCreate, PlantUpdate
from datetime import datetime

router = APIRouter()

# Add a new plant
@router.post("/", response_model=Plant, status_code=status.HTTP_201_CREATED)
async def add_plant(plant_in: PlantCreate):
    new_plant = Plant(**plant_in.model_dump())
    await new_plant.insert()
    return new_plant

# Update state/schedule (GET /plants/{id} per spec)
@router.get("/{id}", response_model=Plant)
async def read_plant_state(id: str):
    plant = await Plant.get(id)
    if not plant:
        raise HTTPException(status_code=404, detail="Plant not found")
    return plant

# Read current state (PATCH /plants/{id} per spec)
@router.patch("/{id}", response_model=Plant)
async def update_plant_state(id: str, update_data: PlantUpdate):
    plant = await Plant.get(id)
    if not plant:
        raise HTTPException(status_code=404, detail="Plant not found")
    
    # Update only the fields provided
    update_dict = update_data.model_dump(exclude_unset=True)
    if update_dict:
        await plant.set(update_dict)
        await plant.set({"last_updated": datetime.utcnow()})
    
    return plant