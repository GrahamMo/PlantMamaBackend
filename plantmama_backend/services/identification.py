from dataclasses import dataclass
from typing import Any, Optional

import httpx

from plantmama_backend.config import settings


@dataclass
class IdentificationResult:
    plant_type: str
    health_status: str
    disease: Optional[dict[str, Any]]


async def identify_from_image(image: str, latitude: Optional[float] = None, longitude: Optional[float] = None) -> IdentificationResult:
    api_key = settings.plant_id_api_key
    if not api_key:
        raise RuntimeError("PLANT_ID_API_KEY is not configured")

    payload: dict[str, Any] = {
        "images": [image],
        "health": "all",
        "classification_level": "species",
    }
    if latitude is not None:
        payload["latitude"] = latitude
    if longitude is not None:
        payload["longitude"] = longitude

    endpoint = f"{settings.plant_id_base_url}/identification"
    headers = {"Api-Key": api_key, "Content-Type": "application/json"}

    async with httpx.AsyncClient(timeout=settings.plant_id_timeout_seconds) as client:
        response = await client.post(endpoint, json=payload, headers=headers)

    if response.status_code >= 400:
        raise RuntimeError(f"Plant.id error {response.status_code}: {response.text}")

    body = response.json()
    result = body.get("result", {})

    suggestions = result.get("classification", {}).get("suggestions", [])
    top_plant = suggestions[0] if suggestions else {}
    plant_type = top_plant.get("name") or "unknown"

    is_healthy_prob = result.get("is_healthy", {}).get("probability")
    if isinstance(is_healthy_prob, (int, float)):
        health_status = str(int(round(is_healthy_prob * 100)))
    else:
        health_status = "100"

    disease_suggestions = result.get("disease", {}).get("suggestions", [])
    top_disease = disease_suggestions[0] if disease_suggestions else None
    disease: Optional[dict[str, Any]] = None
    if top_disease:
        details = top_disease.get("details", {})
        treatment = details.get("treatment", {})
        prevention = treatment.get("prevention")
        biological = treatment.get("biological")
        chemical = treatment.get("chemical")
        treatment_text = prevention or biological or chemical or "No treatment details available"
        disease = {
            "name": top_disease.get("name", "unknown"),
            "confidence": float(top_disease.get("probability", 0.0)),
            "treatment": treatment_text,
        }

    return IdentificationResult(
        plant_type=plant_type,
        health_status=health_status,
        disease=disease,
    )


def is_within_threshold(location: str, point: tuple[float, float], threshold: float = 0.05) -> bool:
    try:
        x_str, y_str = location.split(",")
        plant_x = float(x_str)
        plant_y = float(y_str)
    except (ValueError, AttributeError):
        return False

    target_x, target_y = point
    return abs(plant_x - target_x) <= threshold and abs(plant_y - target_y) <= threshold