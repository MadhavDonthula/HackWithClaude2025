"""Route definitions for the API app."""
from __future__ import annotations

from django.urls import path

from . import views

urlpatterns = [
    path("analyze-risk/", views.AnalyzeRiskView.as_view(), name="analyze-risk"),
    path("earthquakes/", views.EarthquakeListView.as_view(), name="earthquakes"),
    path("wildfires/", views.WildfireListView.as_view(), name="wildfires"),
    path("health/", views.HealthCheckView.as_view(), name="health"),
]
