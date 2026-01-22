from typing import Optional
from beanie import Document, Indexed
from pydantic import BaseModel

# 1. The Database Model (What goes in Mongo)
class Profile(Document):
    username: Indexed(str, unique=True)
    email: Indexed(str, unique=True)
    timezone: str = "EST"
    controller_id: Optional[str] = None

    class Settings:
        name = "profiles"

# 2. The Schemas (What comes from the Frontend)
class ProfileCreate(BaseModel):
    username: str
    email: str
    timezone: str = "EST"

class SystemRegister(BaseModel):
    controller_id: str
    owner_id: str