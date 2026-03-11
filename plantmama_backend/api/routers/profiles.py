from fastapi import APIRouter, HTTPException, status
from plantmama_backend.models.plant import Plant
from plantmama_backend.models.profile import Profile, ProfileCreate, SystemRegister

router = APIRouter()

@router.post("/", response_model=Profile, status_code=status.HTTP_201_CREATED)
async def create_profile(profile_data: ProfileCreate):
    # Check if user already exists
    existing = await Profile.find_one(Profile.username == profile_data.username)
    if existing:
        raise HTTPException(status_code=400, detail="Username already exists")
    
    new_profile = Profile(**profile_data.model_dump())
    await new_profile.insert()
    return new_profile

@router.post("/register_system")
async def register_system(data: SystemRegister):
    # Beanie can search by the string ID directly
    profile = await Profile.get(data.owner_id)
    if not profile:
        raise HTTPException(status_code=404, detail="User not found")
    
    profile.controller_id = data.controller_id
    await profile.save()
    return {"message": f"Controller {data.controller_id} linked to {profile.username}"}

@router.get("/{id}", response_model=Profile)
async def get_profile(id: str):
    profile = await Profile.get(id)
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")
    return profile

# Get all user plants (Controller: Get all plants for a user)
@router.get("/{id}/plants")
async def get_user_plants(id: str):
    profile = await Profile.get(id)
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")
    
    plants = await Plant.find(Plant.owner_id == id).to_list()
    return plants