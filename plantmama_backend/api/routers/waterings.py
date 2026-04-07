from fastapi import APIRouter, HTTPException
from plantmama_backend.models.plant import Plant
from plantmama_backend.models.watering import PlantIdentifyRequest, WateringEvent, WaterEventCreate
from plantmama_backend.services.identification import (
    identify_from_image,
    is_within_threshold,
)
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

# God endpoint for hardware - identify new plants and updating health status based on images. This is a placeholder for the actual image recognition logic that would be implemented later.
# Will recieve image of plant and cordinates. Backend should then check the database to see if there is a plant
# at those coordinates within some threshold and with the same species as the identified plant.
# Use the place holder function identify_plant_from_image to get the plant type from the image. This is a placeholder for the actual image recognition logic that would be implemented later.
# If a plant is found, update the plant's health status based on the image analysis.
# If no plant is found it is the initial setup and we should create a new plant in the database with the identified type and coordinates. We can use the same placeholder function to get the initial health status from the image.
# Also check for disease using the identify_disease_from_image function and update the plant's disease field if a disease is identified. This is a placeholder for the actual disease identification logic that would be implemented later.
@router.post("/identify")
async def identify_plant(request: PlantIdentifyRequest):
    image = request.image
    x, y, z = request.location
    owner_id = request.owner_id
    owner_id = "Capstone"

    '''try:
        identification = await identify_from_image(image=image)
    except RuntimeError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc

    plant_type = identification.plant_type
    health_status = identification.health_status
    disease_info = identification.disease
    '''
    plant_type = "Potted"
    health_status = "All babies health!"

    # Check for existing plant at coordinates (within some threshold)
    #existing_plants = await Plant.find(Plant.owner_id == owner_id).to_list()
    '''for plant in existing_plants:
        if (
            await is_within_threshold(plant.location, (x, y, z))
            and plant.type == plant_type
            and plant.owner_id == owner_id
        ):
            # Update health status and disease info
            update_data = {"health_status": health_status}
            if disease_info:
                update_data["disease"] = disease_info
            await plant.set(update_data)
            return {"message": "Plant updated", "plant_id": plant.id}
    '''
    # If no existing plant, create a new one
    new_plant = Plant(
        type=plant_type,
        location=request.location,
        health_status=health_status,
        owner_id=owner_id,
        image=request.image,
        name="New Plant"
    )
    await new_plant.insert()
    return {"message": "New plant created", "plant_id": str(new_plant.id)}

