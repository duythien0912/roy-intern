from __future__ import annotations

from roy_intern.models import BusinessProfile


def normalize_business_profile(place_seed: dict, extracted_payloads: dict) -> BusinessProfile:
    identity = {
        "name": place_seed.get("business_name"),
        "category": place_seed.get("category"),
        "tagline_candidates": extracted_payloads.get("website_profile", {}).get("about_text_candidates", []),
    }
    location = {
        "address": place_seed.get("address"),
        "coordinates": place_seed.get("coordinates"),
    }
    contact = {
        "phone": place_seed.get("phone"),
        "website": place_seed.get("website_url"),
    }
    reviews = extracted_payloads.get("reviews", {})
    offerings = extracted_payloads.get("offerings", [])
    assets = extracted_payloads.get("images", [])
    completeness_inputs = [identity.get("name"), contact.get("website"), location.get("address")]
    completeness_score = sum(1 for value in completeness_inputs if value) / len(completeness_inputs)

    return BusinessProfile(
        identity=identity,
        location=location,
        contact=contact,
        hours=place_seed.get("hours", {}),
        reviews=reviews,
        offerings=offerings,
        assets=assets,
        brand={"tone_clues": extracted_payloads.get("website_profile", {}).get("brand_tone_clues", [])},
        seo={"city": None, "category": place_seed.get("category")},
        provenance={"place_seed": place_seed, "extracted_payloads": extracted_payloads},
        completeness_score=completeness_score,
    )
