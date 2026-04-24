from roy_intern.models import BusinessProfile
from roy_intern.strategy import generate_site_strategy
from roy_intern.validation import validate_generated_site


def test_validator_blocks_placeholder_content() -> None:
    profile = BusinessProfile(identity={"name": "Cafe Test", "category": "Cafe"})
    strategy = generate_site_strategy(profile)
    report = validate_generated_site(profile, "<html>placeholder</html>", strategy)
    assert report.passed is False
    assert report.issues[0].severity == "blocking"
