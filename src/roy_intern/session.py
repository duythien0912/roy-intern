from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional
from uuid import uuid4

from roy_intern.config import Config
from roy_intern.events import RunEvent
from roy_intern.models import (
    BusinessProfile,
    BusinessSourceCandidate,
    BusinessSourceDocument,
    GeneratedSite,
    SiteStrategy,
    ValidationReport,
)


@dataclass
class RunSession:
    input_url: str
    config: Config
    output_path: Path
    emit_artifacts: bool
    debug: bool
    run_id: str = field(default_factory=lambda: str(uuid4()))
    source_registry: list[BusinessSourceCandidate] = field(default_factory=list)
    raw_documents: list[BusinessSourceDocument] = field(default_factory=list)
    canonical_profile: Optional[BusinessProfile] = None
    site_strategy: Optional[SiteStrategy] = None
    generated_site: Optional[GeneratedSite] = None
    validation_report: Optional[ValidationReport] = None
    artifact_paths: list[str] = field(default_factory=list)
    event_log: list[RunEvent] = field(default_factory=list)
    retry_counts: dict[str, int] = field(default_factory=dict)
    terminal_status: str = "pending"

    def emit(self, event_type: str, message: str, **data: object) -> RunEvent:
        event = RunEvent(event_type=event_type, message=message, data=dict(data))
        self.event_log.append(event)
        return event
