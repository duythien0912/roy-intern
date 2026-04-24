from __future__ import annotations

from urllib.parse import urlparse


def resolve_google_place(place_url: str) -> dict:
    parsed = urlparse(place_url)
    if parsed.scheme not in {"http", "https"}:
        raise ValueError("Place URL must use http or https")
    if "google." not in parsed.netloc or "/maps" not in parsed.path:
        raise ValueError("Unsupported Google Maps place URL")

    slug = parsed.path.rstrip("/").split("/")[-1] or "business"
    business_name = slug.replace("+", " ").replace("-", " ").strip().title() or "Business"
    return {
        "normalized_url": place_url,
        "provider_place_identifier": None,
        "business_name": business_name,
        "category": "Local business",
        "address": None,
        "coordinates": None,
        "phone": None,
        "hours": {},
        "rating": None,
        "review_count": None,
        "website_url": None,
        "initial_confidence_score": 0.6,
        "source_metadata": {"provider": "google_maps_stub"},
    }
