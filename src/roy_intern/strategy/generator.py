from __future__ import annotations

from roy_intern.models import BusinessProfile, SiteStrategy


def generate_site_strategy(profile: BusinessProfile) -> SiteStrategy:
    name = profile.identity.get("name") or "Business"
    category = profile.identity.get("category") or "local business"
    section_order = ["hero", "about", "contact"]
    if profile.offerings:
        section_order.insert(2, "services")

    return SiteStrategy(
        hero_angle=f"Trusted {category.lower()} website for {name}",
        value_proposition=f"Grounded starter site for {name}",
        cta_copy="Contact us",
        top_trust_signals=[signal for signal in [profile.contact.get("website"), profile.contact.get("phone")] if signal],
        section_order=section_order,
        content_blocks={
            "about": {
                "title": f"About {name}",
                "body": f"{name} is presented using verified business details available in current profile.",
            },
            "contact": {
                "title": "Contact",
                "phone": profile.contact.get("phone"),
                "website": profile.contact.get("website"),
                "address": profile.location.get("address"),
            },
            "services": {
                "title": "Services",
                "items": profile.offerings,
            },
        },
        seo_framing={"title": f"{name} | {category}"},
    )
