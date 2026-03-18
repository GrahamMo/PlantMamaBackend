from dataclasses import dataclass
from typing import Any, Optional
import httpx
from pydantic import BaseModel

from plantmama_backend.config import settings

class Disease(BaseModel):
    name: str
    confidence: float
    treatment: str

@dataclass
class IdentificationResult:
    plant_type: str
    health_status: str
    disease: Optional[Disease]

# --- Helper to parse the common API result format ---
def _parse_plant_id_result(result_data: dict[str, Any]) -> IdentificationResult:
    """Parses the 'result' section of the Plant.id response."""
    
    # 1. Parse Plant Type (Classification)
    suggestions = result_data.get("classification", {}).get("suggestions", [])
    plant_type = suggestions[0].get("name") if suggestions else "unknown"

    # 2. Parse Health Status (0.0 - 1.0 -> percentage string)
    is_healthy_prob = result_data.get("is_healthy", {}).get("probability")
    if isinstance(is_healthy_prob, (int, float)):
        health_status = str(int(round(is_healthy_prob * 100)))
    else:
        # Default to 100 if the health check wasn't requested or is missing
        health_status = "100"

    # 3. Parse Disease using Disease(BaseModel)
    disease_suggestions = result_data.get("disease", {}).get("suggestions", [])
    disease: Optional[Disease] = None
    
    if disease_suggestions:
        top_disease = disease_suggestions[0]
        details = top_disease.get("details", {})
        treatment_data = details.get("treatment", {})
        
        # Aggregate treatment text
        treatment_text = (
            treatment_data.get("prevention") or 
            treatment_data.get("biological") or 
            treatment_data.get("chemical") or 
            "No specific treatment details available."
        )
        
        disease = Disease(
            name=top_disease.get("name", "Unknown Disease"),
            confidence=float(top_disease.get("probability", 0.0)),
            treatment=treatment_text
        )

    return IdentificationResult(
        plant_type=plant_type,
        health_status=health_status,
        disease=disease,
    )

# --- POST: Initial Identification ---
async def identify_from_image(
    image: str, 
    latitude: Optional[float] = None, 
    longitude: Optional[float] = None
) -> IdentificationResult:
    api_key = settings.plant_id_api_key
    if not api_key:
        raise RuntimeError("PLANT_ID_API_KEY is not configured")

    endpoint = f"{settings.plant_id_base_url}/health_assessment"
    params = {
        "language": "en",
        "details": "local_name,description,url,treatment,classification,common_names,cause",
        "async": "false"
    }

    payload = {
        "images": [image],
        "health": "only",
        "similar_images": True,
        "latitude": latitude,
        "longitude": longitude,
    }

    headers = {"Api-Key": api_key, "Content-Type": "application/json"}

    async with httpx.AsyncClient(timeout=settings.plant_id_timeout_seconds) as client:
        response = await client.post(endpoint, json=payload, params=params, headers=headers)

    if response.status_code >= 400:
        raise RuntimeError(f"Plant.id error {response.status_code}: {response.text}")

    return _parse_plant_id_result(response.json().get("result", {}))

# --- GET: Retrieve Past or Async Identification ---
async def get_identification_result(access_token: str) -> IdentificationResult:
    """Retrieves a specific identification result by access_token."""
    api_key = settings.plant_id_api_key
    if not api_key:
        raise RuntimeError("PLANT_ID_API_KEY is not configured")

    endpoint = f"{settings.plant_id_base_url}/identification/{access_token}"
    
    # Requesting full details for the disease/health section
    params = {
        "language": "en",
        "details": "common_names,url,description,taxonomy,treatment,cause"
    }
    
    headers = {"Api-Key": api_key}

    async with httpx.AsyncClient(timeout=settings.plant_id_timeout_seconds) as client:
        response = await client.get(endpoint, params=params, headers=headers)

    if response.status_code >= 400:
        raise RuntimeError(f"Plant.id error {response.status_code}: {response.text}")

    body = response.json()
    return _parse_plant_id_result(body.get("result", {}))

import math

async def is_within_threshold(location: tuple[float, float, float], threshold: float = 100.0) -> bool:
    """
    Calculates the 3D distance from the origin (0,0,0).
    Returns True if the point is within the spherical threshold.
    """
    x, y, z = location
    distance = math.sqrt(x**2 + y**2 + z**2)
    return distance <= threshold