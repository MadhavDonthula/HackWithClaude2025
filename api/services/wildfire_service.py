"""Utilities for retrieving and scoring wildfire risk."""
from __future__ import annotations

import csv
import io
import logging
import math
import os
from typing import List

import requests

LOGGER = logging.getLogger(__name__)
FIRMS_ENDPOINT_TEMPLATE = (
    "https://firms.modaps.eosdis.nasa.gov/api/area/csv/{api_key}/VIIRS_NOAA20_NRT/{bounds}/{days}"
)


def fetch_wildfire_data(
    *, latitude: float, longitude: float, radius_miles: float, days: int
) -> dict:
    """Fetch wildfire detections within the requested radius and compute risk."""

    api_key = os.getenv("NASA_FIRMS_API_KEY", "")
    if not api_key:
        raise RuntimeError("NASA FIRMS API key is missing. Set NASA_FIRMS_API_KEY in the environment.")

    bounds = _bounding_box(latitude, longitude, radius_miles)
    bounds_str = ",".join(f"{value:.4f}" for value in bounds)
    url = FIRMS_ENDPOINT_TEMPLATE.format(api_key=api_key, bounds=bounds_str, days=days)
    LOGGER.info("Fetching wildfire data", extra={"url": url})
    try:
        response = requests.get(url, timeout=20)
        response.raise_for_status()
    except requests.RequestException as exc:
        LOGGER.exception("Wildfire API request failed")
        raise RuntimeError("Unable to reach NASA FIRMS API") from exc

    csv_stream = io.StringIO(response.text)
    reader = csv.DictReader(csv_stream)
    wildfires: list[dict] = []
    for row in reader:
        lat = float(row.get("latitude", 0) or 0)
        lng = float(row.get("longitude", 0) or 0)
        distance_km = _haversine(latitude, longitude, lat, lng)
        brightness = float(row.get("bright_ti4", 0) or 0)
        confidence = row.get("confidence", "n/a")
        wildfire = {
            "latitude": lat,
            "longitude": lng,
            "acq_date": row.get("acq_date"),
            "acq_time": row.get("acq_time"),
            "confidence": confidence,
            "brightness": brightness,
            "distance_km": distance_km,
            "risk_score": _calculate_risk_score(
                brightness=brightness,
                confidence=confidence,
                distance_km=distance_km,
                radius_miles=radius_miles,
            ),
        }
        wildfires.append(wildfire)

    aggregate_risk = min(100.0, sum(event["risk_score"] for event in wildfires))
    return {"wildfires": wildfires, "aggregate_risk": aggregate_risk}


def _bounding_box(latitude: float, longitude: float, radius_miles: float) -> List[float]:
    """Create a bounding box around the coordinate for the FIRMS API."""

    miles_per_degree_lat = 69.0
    miles_per_degree_lng = max(math.cos(math.radians(latitude)) * 69.172, 0.1)
    lat_delta = radius_miles / miles_per_degree_lat
    lng_delta = radius_miles / miles_per_degree_lng
    west = longitude - lng_delta
    east = longitude + lng_delta
    south = latitude - lat_delta
    north = latitude + lat_delta
    return [west, south, east, north]


def _haversine(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Compute the great-circle distance in kilometers."""

    radius_earth_km = 6371.0
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    delta_phi = math.radians(lat2 - lat1)
    delta_lambda = math.radians(lon2 - lon1)
    a = (
        math.sin(delta_phi / 2) ** 2
        + math.cos(phi1) * math.cos(phi2) * math.sin(delta_lambda / 2) ** 2
    )
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return radius_earth_km * c


def _calculate_risk_score(
    *, brightness: float, confidence: str, distance_km: float, radius_miles: float
) -> float:
    """Estimate wildfire risk from brightness, confidence, and proximity."""

    confidence_map = {
        "low": 0.3,
        "nominal": 0.6,
        "high": 0.9,
    }
    confidence_weight = confidence_map.get(confidence.lower(), 0.5 if confidence else 0.5)
    brightness_signal = min(brightness / 400, 1) * 50
    radius_km = radius_miles * 1.60934
    proximity_signal = max(0.0, (radius_km - distance_km) / radius_km) * 35
    confidence_signal = confidence_weight * 15
    wind_adjustment = 0.0  # Placeholder until wind data is integrated.
    return round(min(100.0, brightness_signal + proximity_signal + confidence_signal + wind_adjustment), 2)
