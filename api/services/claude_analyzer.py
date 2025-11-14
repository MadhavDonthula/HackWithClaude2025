"""Interface to Anthropic's Claude models for compound risk analysis."""
from __future__ import annotations

import json
import logging
import os
from statistics import mean
from typing import Any, Dict, List

from anthropic import Anthropic, APIStatusError

LOGGER = logging.getLogger(__name__)
DEFAULT_MODEL = "claude-3-5-sonnet-20241022"


def generate_combined_analysis(
    *, earthquakes: List[dict], wildfires: List[dict], earthquake_risk: float, wildfire_risk: float
) -> dict:
    """Generate a structured AI assessment that fuses hazard signals."""

    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        LOGGER.warning("Anthropic API key missing; falling back to heuristic output")
        return _fallback_analysis(earthquakes, wildfires, earthquake_risk, wildfire_risk)

    client = Anthropic(api_key=api_key)
    payload = {
        "earthquake_risk": earthquake_risk,
        "wildfire_risk": wildfire_risk,
        "earthquakes": earthquakes[:50],  # trim to stay within token limits
        "wildfires": wildfires[:50],
    }
    instructions = (
        "You are DisasterGuard AI, a multi-hazard climate risk analyst. "
        "Analyze the provided earthquake and wildfire data. Respond with strict JSON containing the keys: "
        "overall_risk_score (int 0-100), risk_breakdown (object with earthquake/wildfire percentages), "
        "timeline (array of {year, probability, narrative}), financial_impact (object with total_expected_loss and by_year dict), "
        "adaptation_priority (array of {measure, roi, payback_years, description}), and analysis (string)."
    )
    try:
        message = client.messages.create(
            model=DEFAULT_MODEL,
            max_tokens=800,
            temperature=0.2,
            system="Respond in valid JSON only; no markdown.",
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": f"Instructions: {instructions}\nInput: {json.dumps(payload)}",
                        }
                    ],
                }
            ],
        )
        raw_text = message.content[0].text
        LOGGER.info("Claude response received", extra={"length": len(raw_text)})
        data = json.loads(raw_text)
        return data
    except (APIStatusError, json.JSONDecodeError, ValueError) as exc:
        LOGGER.exception("Claude analysis failed; returning heuristic output")
        return _fallback_analysis(
            earthquakes,
            wildfires,
            earthquake_risk,
            wildfire_risk,
            extra_analysis=str(exc),
        )


def _fallback_analysis(
    earthquakes: List[dict],
    wildfires: List[dict],
    earthquake_risk: float,
    wildfire_risk: float,
    extra_analysis: str | None = None,
) -> dict:
    """Provide a deterministic analysis when Claude is unavailable."""

    overall_risk = min(100, round((earthquake_risk * 0.55 + wildfire_risk * 0.45)))
    timeline = [
        {"year": 2025, "probability": min(0.9, earthquake_risk / 100), "narrative": "Elevated seismic shaking potential"},
        {"year": 2026, "probability": min(0.85, wildfire_risk / 100 + 0.1), "narrative": "Peak wildfire season with fuel build-up"},
        {"year": 2028, "probability": min(0.75, (earthquake_risk + wildfire_risk) / 200 + 0.2), "narrative": "Compound events may stress infrastructure"},
    ]
    total_loss = round(overall_risk * 1.5 * 1_000_000)
    financials = {
        "total_expected_loss": total_loss,
        "by_year": {
            "2025": round(total_loss * 0.35),
            "2026": round(total_loss * 0.4),
            "2027": round(total_loss * 0.25),
        },
    }
    adaptation = [
        {
            "measure": "Seismic retrofits for critical facilities",
            "roi": "18%",
            "payback_years": 5,
            "description": "Strengthen hospitals, water plants, and schools located within 30 miles of major faults.",
        },
        {
            "measure": "Wildfire defensible space program",
            "roi": "22%",
            "payback_years": 3,
            "description": "Vegetation thinning and ember-resistant upgrades for 5,000 homes in WUI zones.",
        },
        {
            "measure": "Distributed microgrids and backup water storage",
            "roi": "15%",
            "payback_years": 6,
            "description": "Keeps evacuation hubs operational during concurrent hazards.",
        },
    ]

    risk_breakdown_total = max(earthquake_risk + wildfire_risk, 1)
    risk_breakdown = {
        "earthquake": round((earthquake_risk / risk_breakdown_total) * 100, 2),
        "wildfire": round((wildfire_risk / risk_breakdown_total) * 100, 2),
    }

    qualitative_notes = [
        f"Average earthquake magnitude observed: {round(mean([e['magnitude'] for e in earthquakes]) if earthquakes else 0, 2)}",
        f"Active fire observations sampled: {len(wildfires)}",
    ]
    if extra_analysis:
        qualitative_notes.append(f"AI analyzer unavailable: {extra_analysis}")

    return {
        "overall_risk_score": overall_risk,
        "risk_breakdown": risk_breakdown,
        "timeline": timeline,
        "financial_impact": financials,
        "adaptation_priority": adaptation,
        "analysis": " | ".join(qualitative_notes),
    }
