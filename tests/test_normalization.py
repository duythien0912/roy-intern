from roy_intern.models import BusinessProfile
from roy_intern.normalization import normalize_business_profile


def test_normalization_returns_business_profile() -> None:
    profile = normalize_business_profile(
        {"business_name": "Cafe Test", "category": "Cafe", "hours": {}},
        {"website_profile": {}, "reviews": {}, "offerings": [], "images": []},
    )
    assert isinstance(profile, BusinessProfile)
    assert profile.identity["name"] == "Cafe Test"
