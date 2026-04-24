from roy_intern.models import BusinessProfile
from roy_intern.rendering import render_html_site
from roy_intern.strategy import generate_site_strategy


def test_renderer_returns_html_document() -> None:
    profile = BusinessProfile(identity={"name": "Cafe Test", "category": "Cafe"})
    strategy = generate_site_strategy(profile)
    generated = render_html_site(profile, strategy)
    assert generated.html.startswith("<!doctype html>")
    assert "Cafe Test" in generated.html
