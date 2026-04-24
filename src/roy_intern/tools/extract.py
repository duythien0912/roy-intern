from __future__ import annotations

from roy_intern.models import BusinessSourceDocument


def extract_official_website_profile(document: BusinessSourceDocument) -> dict:
    return {
        "about_text_candidates": [],
        "service_candidates": [],
        "booking_links": [],
        "emails": [],
        "phones": [],
        "brand_tone_clues": [],
        "amenities": [],
        "image_candidates": [],
        "provenance": {"source": document.canonical_url},
    }


def extract_reviews(documents: list[BusinessSourceDocument]) -> dict:
    return {
        "aggregate_rating": None,
        "total_review_count": None,
        "representative_quote_candidates": [],
        "positive_themes": [],
        "negative_themes": [],
        "repeated_keywords": [],
        "confidence": 0.0,
        "provenance": {},
    }


def extract_menu_or_services(documents: list[BusinessSourceDocument]) -> list[dict]:
    return []
