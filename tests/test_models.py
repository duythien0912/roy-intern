from roy_intern.models import BusinessProfile, SiteStrategy


def test_models_instantiate() -> None:
    profile = BusinessProfile(identity={"name": "Cafe"})
    strategy = SiteStrategy(section_order=["hero"])
    assert profile.identity["name"] == "Cafe"
    assert strategy.section_order == ["hero"]
