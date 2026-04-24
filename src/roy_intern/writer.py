from __future__ import annotations

import json
from pathlib import Path

from roy_intern.models import BusinessProfile, GeneratedSite, SiteStrategy, ValidationReport


def write_output_artifacts(
    output_path: Path,
    generated_site: GeneratedSite,
    emit_artifacts: bool,
    profile: BusinessProfile,
    strategy: SiteStrategy,
    validation_report: ValidationReport,
) -> list[str]:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(generated_site.html, encoding="utf-8")
    artifact_paths = [str(output_path)]

    if emit_artifacts:
        profile_path = output_path.with_suffix(".profile.json")
        strategy_path = output_path.with_suffix(".strategy.json")
        validation_path = output_path.with_suffix(".validation.json")
        profile_path.write_text(profile.model_dump_json(indent=2), encoding="utf-8")
        strategy_path.write_text(json.dumps(strategy.model_dump(), indent=2), encoding="utf-8")
        validation_path.write_text(validation_report.model_dump_json(indent=2), encoding="utf-8")
        artifact_paths.extend([str(profile_path), str(strategy_path), str(validation_path)])

    return artifact_paths
