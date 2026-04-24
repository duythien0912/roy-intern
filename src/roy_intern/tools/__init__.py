from roy_intern.tools.base import ToolRegistry, ToolSpec
from roy_intern.tools.discovery import discover_business_sources
from roy_intern.tools.extract import (
    extract_menu_or_services,
    extract_official_website_profile,
    extract_reviews,
)
from roy_intern.tools.fetch import fetch_source_document
from roy_intern.tools.images import extract_images
from roy_intern.tools.place import resolve_google_place


def create_tool_registry() -> ToolRegistry:
    registry = ToolRegistry()
    registry.register(ToolSpec("resolve_google_place", "Resolve Google Maps URL into place seed", resolve_google_place))
    registry.register(ToolSpec("discover_business_sources", "Find additional business sources", discover_business_sources))
    registry.register(ToolSpec("fetch_source_document", "Fetch source candidate content", fetch_source_document))
    registry.register(ToolSpec("extract_official_website_profile", "Extract official website profile data", extract_official_website_profile))
    registry.register(ToolSpec("extract_reviews", "Extract review themes and quotes", extract_reviews))
    registry.register(ToolSpec("extract_menu_or_services", "Extract business offerings", extract_menu_or_services))
    registry.register(ToolSpec("extract_images", "Extract image candidates", extract_images))
    return registry
