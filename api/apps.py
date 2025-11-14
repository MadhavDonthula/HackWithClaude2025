"""App configuration for the API layer."""
from __future__ import annotations

from django.apps import AppConfig


class ApiConfig(AppConfig):
    """Metadata for the DisasterGuard API app."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "api"
