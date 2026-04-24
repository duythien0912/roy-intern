from __future__ import annotations

from roy_intern.models import BusinessSourceCandidate


def discover_business_sources(place_seed: dict) -> list[BusinessSourceCandidate]:
    website_url = place_seed.get("website_url")
    if not website_url:
        return []
    return [
        BusinessSourceCandidate(
            source_type="official website",
            url=website_url,
            title=place_seed.get("business_name"),
            match_confidence=0.9,
            match_rationale="Derived from root place seed website URL",
            provenance={"from": "place_seed.website_url"},
        )
    ]
