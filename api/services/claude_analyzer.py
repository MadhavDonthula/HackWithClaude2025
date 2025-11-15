"""Interface to Anthropic's Claude models for compound risk analysis."""
from __future__ import annotations

import json
import logging
import os
from statistics import mean
from typing import Any, Dict, List

from anthropic import Anthropic, APIStatusError

LOGGER = logging.getLogger(__name__)
DEFAULT_MODEL = "claude-sonnet-4-20250514"


def _strip_markdown_json(text: str) -> str:
    """Remove markdown code fences from JSON responses."""
    text = text.strip()
    # Remove ```json or ``` wrappers
    if text.startswith("```"):
        # Find the first newline after ```
        first_newline = text.find("\n")
        if first_newline != -1:
            text = text[first_newline + 1:]
        # Remove trailing ```
        if text.endswith("```"):
            text = text[:-3]
    return text.strip()


def _repair_truncated_json(text: str) -> str:
    """Attempt to repair JSON with unterminated strings or incomplete structures."""
    # Count quotes (accounting for escaped quotes)
    quote_count = 0
    i = 0
    while i < len(text):
        if text[i] == '\\' and i + 1 < len(text):
            i += 2  # Skip escaped character
            continue
        if text[i] == '"':
            quote_count += 1
        i += 1
    
    # If odd number of quotes, the last string is unterminated
    if quote_count % 2 == 1:
        # Find the last quote position and close the string
        last_quote = text.rfind('"')
        if last_quote >= 0:
            # Simply append closing quote at the end
            text = text.rstrip() + '"'
    
    # Close any open braces/brackets
    open_braces = text.count('{') - text.count('}')
    open_brackets = text.count('[') - text.count(']')
    
    if open_braces > 0:
        text += '}' * open_braces
    if open_brackets > 0:
        text += ']' * open_brackets
    
    return text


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
            max_tokens=2000,
            temperature=0.2,
            system="Respond in valid JSON only; no markdown. Ensure all strings are properly closed.",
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
        raw_text = _extract_text(message)
        LOGGER.info("Claude response received", extra={"length": len(raw_text)})
        
        # Strip markdown code fences if present
        cleaned_text = _strip_markdown_json(raw_text)
        
        try:
            data = json.loads(cleaned_text)
        except json.JSONDecodeError as parse_exc:
            LOGGER.warning(
                "Initial JSON parse failed, attempting repair: %s",
                cleaned_text[:250],
            )
            # Try to repair truncated JSON
            repaired = _repair_truncated_json(cleaned_text)
            try:
                data = json.loads(repaired)
                LOGGER.info("JSON repair successful")
            except json.JSONDecodeError:
                LOGGER.warning(
                    "JSON repair failed: %s",
                    repaired[:250],
                    exc_info=parse_exc,
                )
                raise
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


def _extract_text(message: Any) -> str:
    """Combine textual segments from the Claude response."""

    content = getattr(message, "content", []) or []
    text_chunks: list[str] = []
    for part in content:
        if isinstance(part, dict):
            if part.get("type") == "text":
                text_chunks.append(part.get("text", ""))
        else:
            if getattr(part, "type", None) == "text":
                text_chunks.append(getattr(part, "text", ""))
    combined = "".join(text_chunks).strip()
    if not combined:
        raise ValueError("Claude returned no text content to parse")
    return combined