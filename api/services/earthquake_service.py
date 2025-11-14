"""Utilities for retrieving and scoring earthquake risk."""
from __future__ import annotations

import logging
import math
from datetime import datetime, timedelta
from typing import Any, Dict, List

import requests

LOGGER = logging.getLogger(__name__)
USGS_ENDPOINT = "https://earthquake.usgs.gov/fdsnws/event/1/query"
KM_PER_MILE = 1.60934


def fetch_earthquake_data(
    *, latitude: float, longitude: float, radius_miles: float, days: int
) -> dict:
    """Fetch earthquake events near a coordinate and compute a risk score."""

    radius_km = radius_miles * KM_PER_MILE
    start_time = datetime.utcnow() - timedelta(days=days)
    params = {
        "format": "geojson",
        "latitude": latitude,
        "longitude": longitude,
        "maxradiuskm": radius_km,
        "starttime": start_time.strftime("%Y-%m-%d"),
        "endtime": datetime.utcnow().strftime("%Y-%m-%d"),
        "orderby": "time",
    }
    LOGGER.info("Fetching earthquake data", extra={"params": params})
    try:
        response = requests.get(USGS_ENDPOINT, params=params, timeout=15)
        response.raise_for_status()
    except requests.RequestException as exc:
        LOGGER.exception("Earthquake API request failed")
        raise RuntimeError("Unable to reach USGS Earthquake API") from exc

    payload = response.json()
    features: List[Dict[str, Any]] = payload.get("features", [])

    earthquakes: list[dict] = []
    for feature in features:
        properties = feature.get("properties", {})
        geometry = feature.get("geometry", {})
        coords = geometry.get("coordinates", [None, None, None])
        magnitude = properties.get("mag") or 0.0
        quake_lat = coords[1]
        quake_lng = coords[0]
        depth_km = coords[2] if len(coords) > 2 else None
        distance_km = _haversine(latitude, longitude, quake_lat, quake_lng)
        earthquakes.append(
            {
                "magnitude": magnitude,
                "place": properties.get("place", "Unknown location"),
                "time": properties.get("time"),
                "depth_km": depth_km,
                "distance_km": distance_km,
                "risk_score": _calculate_risk_score(
                    magnitude=magnitude,
                    distance_km=distance_km,
                    radius_km=radius_km,
                    event_count=len(features),
                ),
            }
        )

    aggregate_risk = min(
        100,
        sum(event["risk_score"] for event in earthquakes),
    )

    return {"earthquakes": earthquakes, "aggregate_risk": aggregate_risk}


def _haversine(lat1: float, lon1: float, lat2: float | None, lon2: float | None) -> float:
    """Calculate spherical distance in kilometers between two coordinates."""

    if lat2 is None or lon2 is None:
        return 0.0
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
    *, magnitude: float, distance_km: float, radius_km: float, event_count: int
) -> float:
    """Estimate risk using magnitude, proximity, and historical frequency."""

    # Magnitude carries the strongest signal; scale to 0-60.
    magnitude_signal = max(magnitude, 0) / 10 * 60
    # Proximity rewards closer events. Distance beyond the search radius dwindles risk.
    proximity_signal = max(0.0, (radius_km - distance_km) / radius_km) * 25
    # Frequency: more events recently indicates heightened risk.
    frequency_signal = min(event_count / 10 * 15, 15)
    return round(min(100.0, magnitude_signal + proximity_signal + frequency_signal), 2)
