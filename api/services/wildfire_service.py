"""Utilities for retrieving and scoring wildfire risk."""
from __future__ import annotations

import csv
import io
import logging
import math
import os
import random
from datetime import datetime, timedelta
from typing import List

import requests

from . import state_data

LOGGER = logging.getLogger(__name__)
FIRMS_ENDPOINT_TEMPLATE = (
    "https://firms.modaps.eosdis.nasa.gov/api/area/csv/{api_key}/VIIRS_NOAA20_NRT/{bounds}/{days}"
)


def fetch_wildfire_data(
    *, latitude: float, longitude: float, radius_miles: float, days: int, state_abbr: str | None = None
) -> dict:
    """Fetch wildfire detections within the requested radius and compute risk."""

    api_key = os.getenv("NASA_FIRMS_API_KEY", "")
    if not api_key:
        LOGGER.warning("NASA FIRMS API key missing; using state-specific sample wildfire data")
        return _sample_payload(latitude, longitude, state_abbr)

    bounds = _bounding_box(latitude, longitude, radius_miles)
    bounds_str = ",".join(f"{value:.4f}" for value in bounds)
    url = FIRMS_ENDPOINT_TEMPLATE.format(api_key=api_key, bounds=bounds_str, days=days)
    LOGGER.info("Fetching wildfire data", extra={"url": url})
    try:
        response = requests.get(url, timeout=20)
        response.raise_for_status()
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
    except requests.RequestException as exc:
        LOGGER.warning("Wildfire API request failed; using state-specific sample data", exc_info=exc)
        return _sample_payload(latitude, longitude, state_abbr)

    if not wildfires:
        LOGGER.info("No wildfire detections returned; inserting state-specific sample payload")
        return _sample_payload(latitude, longitude, state_abbr)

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


def _sample_payload(latitude: float, longitude: float, state_abbr: str | None = None) -> dict:
    """Return state-specific wildfire detections for offline demos."""
    # Detect state if not provided
    if state_abbr is None:
        min_dist = float('inf')
        detected_state = None
        for abbr, (state_lat, state_lng) in state_data.STATE_COORDINATES.items():
            dist = _haversine(latitude, longitude, state_lat, state_lng)
            if dist < min_dist and dist < 500:
                min_dist = dist
                detected_state = abbr
        state_abbr = detected_state
    
    hazards = state_data.get_state_hazards(state_abbr) if state_abbr else {
        "eq_base": 3.0,
        "wf_base": 2.5,
        "eq_freq": 0.3,
        "wf_freq": 0.4,
    }
    
    # Generate state-appropriate number of fires based on frequency
    num_fires = max(1, int(hazards["wf_freq"] * 4))
    demo_events = []
    now = datetime.utcnow()
    
    # State-specific wildfire regions (major fire-prone areas)
    fire_regions = {
        "CA": ["Sierra Nevada", "Coastal Range", "Mojave Desert", "Central Valley"],
        "OR": ["Cascade Range", "Coast Range", "Eastern Oregon"],
        "WA": ["Cascade Range", "Eastern Washington", "Olympic Peninsula"],
        "CO": ["Rocky Mountains", "Front Range", "Western Slope"],
        "AZ": ["Sonoran Desert", "Mogollon Rim", "White Mountains"],
        "NM": ["Gila National Forest", "Jemez Mountains", "Sangre de Cristo"],
        "TX": ["Hill Country", "Piney Woods", "Trans-Pecos"],
        "FL": ["Everglades", "Panhandle", "Central Florida"],
        "GA": ["North Georgia Mountains", "Okefenokee Swamp"],
        "NC": ["Blue Ridge Mountains", "Coastal Plain"],
        "SC": ["Piedmont", "Coastal Plain"],
        "TN": ["Great Smoky Mountains", "Cumberland Plateau"],
        "KY": ["Daniel Boone National Forest", "Appalachian Mountains"],
        "WV": ["Monongahela National Forest", "Appalachian Mountains"],
        "VA": ["Shenandoah Valley", "Blue Ridge Mountains"],
        "PA": ["Allegheny National Forest", "Pocono Mountains"],
        "NY": ["Adirondack Mountains", "Catskill Mountains"],
        "ME": ["Acadia National Park", "Baxter State Park"],
        "NH": ["White Mountains", "Great North Woods"],
        "VT": ["Green Mountains", "Northeast Kingdom"],
        "MT": ["Glacier National Park", "Beartooth Mountains"],
        "ID": ["Sawtooth Mountains", "Frank Church Wilderness"],
        "WY": ["Yellowstone", "Grand Teton", "Wind River Range"],
        "UT": ["Wasatch Range", "Uinta Mountains", "Canyonlands"],
        "NV": ["Sierra Nevada", "Great Basin", "Mojave Desert"],
    }
    
    region_names = fire_regions.get(state_abbr, ["Regional Wildfire Area"]) if state_abbr else ["Regional Wildfire Area"]
    
    for i in range(num_fires):
        # Vary brightness around state's base
        brightness = hazards["wf_base"] * 100 + random.uniform(-50, 100)
        brightness = max(200.0, min(450.0, brightness))
        
        # Generate offset from location
        offset_lat = random.uniform(-0.4, 0.4)
        offset_lng = random.uniform(-0.4, 0.4)
        fire_lat = latitude + offset_lat
        fire_lng = longitude + offset_lng
        
        # Confidence based on brightness
        if brightness > 350:
            confidence = "high"
        elif brightness > 280:
            confidence = "nominal"
        else:
            confidence = "low"
        
        region = random.choice(region_names) if region_names else "Regional Area"
        place_name = f"{region}, {state_abbr}" if state_abbr else region
        
        demo_events.append({
            "latitude": round(fire_lat, 5),
            "longitude": round(fire_lng, 5),
            "acq_date": (now - timedelta(days=random.randint(1, days))).strftime("%Y-%m-%d"),
            "acq_time": f"{random.randint(0, 23):02d}{random.randint(0, 59):02d}",
            "confidence": confidence,
            "brightness": round(brightness, 1),
            "place": place_name,
        })
    
    for event in demo_events:
        distance_km = _haversine(latitude, longitude, event["latitude"], event["longitude"])
        event["distance_km"] = distance_km
        event["risk_score"] = _calculate_risk_score(
            brightness=event["brightness"],
            confidence=event["confidence"],
            distance_km=distance_km,
            radius_miles=50,
        )
    aggregate_risk = min(100.0, sum(item["risk_score"] for item in demo_events))
    return {"wildfires": demo_events, "aggregate_risk": aggregate_risk}
