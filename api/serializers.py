"""Serializers and validators for DisasterGuard API endpoints."""
from __future__ import annotations

from rest_framework import serializers


class AnalyzeRiskRequestSerializer(serializers.Serializer):
    """Validate input for the risk analysis endpoint."""

    address = serializers.CharField(required=False, allow_blank=True)
    latitude = serializers.FloatField(required=False)
    longitude = serializers.FloatField(required=False)
    radius = serializers.FloatField(required=False, min_value=1, default=50)
    earthquake_days = serializers.IntegerField(required=False, min_value=1, max_value=90, default=30)
    wildfire_days = serializers.IntegerField(required=False, min_value=1, max_value=10, default=7)

    def validate(self, attrs: dict) -> dict:
        """Ensure either an address or coordinates are provided."""
        address = attrs.get("address")
        lat = attrs.get("latitude")
        lng = attrs.get("longitude")
        if not address and (lat is None or lng is None):
            raise serializers.ValidationError(
                "Provide an address or both latitude and longitude values."
            )
        return attrs


class EarthquakeQuerySerializer(serializers.Serializer):
    """Validate parameters for the earthquake lookup endpoint."""

    latitude = serializers.FloatField()
    longitude = serializers.FloatField()
    radius = serializers.FloatField(required=False, min_value=1, default=50)
    days = serializers.IntegerField(required=False, min_value=1, max_value=90, default=30)


class WildfireQuerySerializer(serializers.Serializer):
    """Validate parameters for the wildfire lookup endpoint."""

    latitude = serializers.FloatField()
    longitude = serializers.FloatField()
    radius = serializers.FloatField(required=False, min_value=1, default=50)
    days = serializers.IntegerField(required=False, min_value=1, max_value=10, default=7)
