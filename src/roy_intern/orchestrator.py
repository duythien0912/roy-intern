from __future__ import annotations

from pathlib import Path
from urllib.parse import urlparse

from roy_intern.models import RunResult
from roy_intern.normalization import normalize_business_profile
from roy_intern.rendering import render_html_site
from roy_intern.session import RunSession
from roy_intern.strategy import generate_site_strategy
from roy_intern.tools import create_tool_registry
from roy_intern.validation import validate_generated_site
from roy_intern.writer import write_output_artifacts


def _validate_input_url(place_url: str) -> None:
    parsed = urlparse(place_url)
    if parsed.scheme not in {"http", "https"} or not parsed.netloc:
        raise ValueError("Invalid URL")
    if "google." not in parsed.netloc or "/maps" not in parsed.path:
        raise ValueError("Unsupported Google Maps place URL")


def run_session(session: RunSession) -> RunResult:
    registry = create_tool_registry()

    try:
        session.emit("run_started", "Starting one-shot generation run", place_url=session.input_url)
        _validate_input_url(session.input_url)

        place_seed = registry.call("resolve_google_place", session.input_url)
        if (place_seed.get("initial_confidence_score") or 0.0) < 0.5:
            raise ValueError("Identity confidence too low")
        session.emit("place_resolved", "Resolved Google Maps place", place_seed=place_seed)

        sources = registry.call("discover_business_sources", place_seed)
        session.source_registry = sources
        session.emit("sources_discovered", "Discovered business sources", count=len(sources))

        documents = []
        for source in sources:
            document = registry.call("fetch_source_document", source)
            documents.append(document)
            session.emit("source_fetched", "Fetched source document", source_url=source.url, fetch_status=document.fetch_status)
        session.raw_documents = documents

        extracted_payloads = {
            "website_profile": registry.call("extract_official_website_profile", documents[0]) if documents else {},
            "reviews": registry.call("extract_reviews", documents),
            "offerings": registry.call("extract_menu_or_services", documents),
            "images": registry.call("extract_images", documents),
        }

        profile = normalize_business_profile(place_seed, extracted_payloads)
        if not profile.identity.get("name"):
            raise ValueError("Canonical profile missing business identity")
        session.canonical_profile = profile
        session.emit("profile_normalized", "Normalized canonical business profile", completeness_score=profile.completeness_score)

        strategy = generate_site_strategy(profile)
        session.site_strategy = strategy
        session.emit("strategy_generated", "Generated site strategy", section_order=strategy.section_order)

        generated_site = render_html_site(profile, strategy)
        session.generated_site = generated_site
        session.emit("html_rendered", "Rendered HTML site", section_presence=generated_site.section_presence)

        validation_report = validate_generated_site(profile, generated_site.html, strategy)
        session.validation_report = validation_report
        if not validation_report.passed:
            raise ValueError("Validation failed")
        session.emit("validation_passed", "Validation passed", issue_count=len(validation_report.issues))

        artifact_paths = write_output_artifacts(
            output_path=session.output_path,
            generated_site=generated_site,
            emit_artifacts=session.emit_artifacts,
            profile=profile,
            strategy=strategy,
            validation_report=validation_report,
        )
        session.artifact_paths = artifact_paths
        session.terminal_status = "success"
        session.emit("output_written", "Wrote output artifacts", paths=artifact_paths)
        return RunResult(
            success=True,
            html_path=str(Path(artifact_paths[0])),
            artifact_paths=artifact_paths,
            validation_report=validation_report,
            generated_site=generated_site,
        )
    except Exception as exc:
        session.terminal_status = "failed"
        session.emit("run_failed", str(exc))
        return RunResult(success=False, error=str(exc), artifact_paths=session.artifact_paths, validation_report=session.validation_report)
