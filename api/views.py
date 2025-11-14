"""REST API views for DisasterGuard."""
from __future__ import annotations

import logging
from typing import Tuple

import requests
from django.http import HttpRequest
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from .serializers import (
    AnalyzeRiskRequestSerializer,
    EarthquakeQuerySerializer,
    WildfireQuerySerializer,
)
from .services import claude_analyzer, earthquake_service, wildfire_service

LOGGER = logging.getLogger(__name__)


class AnalyzeRiskView(APIView):
    """Main endpoint that fuses all hazard intelligence."""

    def post(self, request: HttpRequest) -> Response:
        serializer = AnalyzeRiskRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        validated = serializer.validated_data
        LOGGER.info(
            "Analyze risk request received",
            extra={"address": validated.get("address"), "radius": validated.get("radius", 50)},
        )
        try:
            latitude, longitude = _resolve_coordinates(validated)
        except RuntimeError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_400_BAD_REQUEST)
        radius = validated.get("radius", 50.0)
        try:
            earthquake_payload = earthquake_service.fetch_earthquake_data(
                latitude=latitude,
                longitude=longitude,
                radius_miles=radius,
                days=validated.get("earthquake_days", 30),
            )
            wildfire_payload = wildfire_service.fetch_wildfire_data(
                latitude=latitude,
                longitude=longitude,
                radius_miles=radius,
                days=validated.get("wildfire_days", 7),
            )
            analysis = claude_analyzer.generate_combined_analysis(
                earthquakes=earthquake_payload["earthquakes"],
                wildfires=wildfire_payload["wildfires"],
                earthquake_risk=earthquake_payload["aggregate_risk"],
                wildfire_risk=wildfire_payload["aggregate_risk"],
            )
        except RuntimeError as exc:
            LOGGER.exception("Risk analysis failed")
            return Response({"detail": str(exc)}, status=status.HTTP_502_BAD_GATEWAY)

        response_payload = {
            "overall_risk_score": analysis.get("overall_risk_score", 0),
            "earthquakes": earthquake_payload["earthquakes"],
            "wildfires": wildfire_payload["wildfires"],
            "risk_breakdown": analysis.get("risk_breakdown", {}),
            "timeline": analysis.get("timeline", []),
            "financial_impact": analysis.get("financial_impact", {}),
            "adaptation_priority": analysis.get("adaptation_priority", []),
            "analysis": analysis.get("analysis", "No AI analysis available."),
        }
        return Response(response_payload, status=status.HTTP_200_OK)


def _resolve_coordinates(validated_data: dict) -> Tuple[float, float]:
    """Return coordinates from direct input or geocode the provided address."""

    latitude = validated_data.get("latitude")
    longitude = validated_data.get("longitude")
    address = validated_data.get("address")
    if latitude is not None and longitude is not None:
        return float(latitude), float(longitude)
    if not address:
        raise RuntimeError("Unable to resolve coordinates without an address or lat/lng")
    try:
        geocode_resp = requests.get(
            "https://nominatim.openstreetmap.org/search",
            params={"q": address, "format": "json", "limit": 1},
            headers={"User-Agent": "DisasterGuard/1.0"},
            timeout=10,
        )
        geocode_resp.raise_for_status()
        results = geocode_resp.json()
        if not results:
            raise RuntimeError("Address not found")
        return float(results[0]["lat"]), float(results[0]["lon"])
    except requests.RequestException as exc:
        LOGGER.exception("Geocoding failed")
        raise RuntimeError("Unable to geocode the provided address") from exc


class EarthquakeListView(APIView):
    """Return earthquake observations for a location."""

    def get(self, request: HttpRequest) -> Response:
        serializer = EarthquakeQuerySerializer(data=request.query_params)
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        LOGGER.info("Earthquake lookup", extra=params)
        try:
            payload = earthquake_service.fetch_earthquake_data(
                latitude=params["latitude"],
                longitude=params["longitude"],
                radius_miles=params.get("radius", 50.0),
                days=params.get("days", 30),
            )
        except RuntimeError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_502_BAD_GATEWAY)
        return Response(payload, status=status.HTTP_200_OK)


class WildfireListView(APIView):
    """Return wildfire detections for a location."""

    def get(self, request: HttpRequest) -> Response:
        serializer = WildfireQuerySerializer(data=request.query_params)
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        LOGGER.info("Wildfire lookup", extra=params)
        try:
            payload = wildfire_service.fetch_wildfire_data(
                latitude=params["latitude"],
                longitude=params["longitude"],
                radius_miles=params.get("radius", 50.0),
                days=params.get("days", 7),
            )
        except RuntimeError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_502_BAD_GATEWAY)
        return Response(payload, status=status.HTTP_200_OK)


class HealthCheckView(APIView):
    """Simple health probe for uptime monitoring."""

    authentication_classes: list = []
    permission_classes: list = []

    def get(self, request: HttpRequest) -> Response:
        return Response(
            {
                "status": "ok",
                "service": "DisasterGuard API",
                "endpoints": [
                    "/api/analyze-risk/",
                    "/api/earthquakes/",
                    "/api/wildfires/",
                ],
            },
            status=status.HTTP_200_OK,
        )
