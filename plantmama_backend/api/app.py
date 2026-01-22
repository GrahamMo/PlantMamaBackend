import logging
from contextlib import asynccontextmanager
from typing import AsyncGenerator

from fastapi import FastAPI
from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie

from plantmama_backend.config import settings
from plantmama_backend.models import __all_models__

from plantmama_backend.api.routers.profiles import router as profiles_router
from plantmama_backend.api.routers.plants import router as plants_router
from plantmama_backend.api.routers.events import router as events_router
from plantmama_backend.api.routers.waterings import router as waterings_router

@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    client = AsyncIOMotorClient(settings.mongodb_url)
    await init_beanie(
        database=client[settings.database_name],
        document_models=__all_models__
    )
    logging.info("Connected to MongoDB and initialized Beanie ODM")
    yield
    client.close()
    logging.info("MongoDB connection closed")

app = FastAPI(
    title="PlantMama Backend", 
    description="Database Wrapper for Plant Mama - Plant Management & Watering System",
    lifespan=lifespan
)

app.include_router(profiles_router, prefix="/profiles", tags=["Profiles"])
app.include_router(waterings_router, prefix="/watering", tags=["Watering"])
app.include_router(plants_router, prefix="/plants", tags=["Plant Management"])
app.include_router(events_router, prefix="/events", tags=["Events & Alerts"])

@app.get("/health")
async def health():
    return {"status": "healthy", "service": "plantmama_backend"}