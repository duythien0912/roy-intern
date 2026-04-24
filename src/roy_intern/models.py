from __future__ import annotations

from typing import Any, Optional

from pydantic import BaseModel, Field


class BusinessSourceCandidate(BaseModel):
    source_type: str
    url: str
    title: Optional[str] = None
    match_confidence: Optional[float] = None
    match_rationale: Optional[str] = None
    provenance: dict[str, Any] = Field(default_factory=dict)


class BusinessSourceDocument(BaseModel):
    source: BusinessSourceCandidate
    content_type: Optional[str] = None
    fetched_body: Optional[str] = None
    fetch_status: str = "pending"
    canonical_url: Optional[str] = None
    metadata: dict[str, Any] = Field(default_factory=dict)


class BusinessConflict(BaseModel):
    field_name: str
    values: list[Any] = Field(default_factory=list)
    resolution: Optional[str] = None
    blocking: bool = False


class BusinessProfile(BaseModel):
    identity: dict[str, Any] = Field(default_factory=dict)
    location: dict[str, Any] = Field(default_factory=dict)
    contact: dict[str, Any] = Field(default_factory=dict)
    hours: dict[str, Any] = Field(default_factory=dict)
    reviews: dict[str, Any] = Field(default_factory=dict)
    offerings: list[dict[str, Any]] = Field(default_factory=list)
    assets: list[dict[str, Any]] = Field(default_factory=list)
    brand: dict[str, Any] = Field(default_factory=dict)
    seo: dict[str, Any] = Field(default_factory=dict)
    provenance: dict[str, Any] = Field(default_factory=dict)
    completeness_score: float = 0.0


class SiteStrategy(BaseModel):
    hero_angle: Optional[str] = None
    value_proposition: Optional[str] = None
    cta_copy: Optional[str] = None
    top_trust_signals: list[str] = Field(default_factory=list)
    section_order: list[str] = Field(default_factory=list)
    content_blocks: dict[str, Any] = Field(default_factory=dict)
    seo_framing: dict[str, Any] = Field(default_factory=dict)


class ValidationIssue(BaseModel):
    severity: str
    message: str
    field_name: Optional[str] = None


class ValidationReport(BaseModel):
    passed: bool
    issues: list[ValidationIssue] = Field(default_factory=list)
    unsupported_claims: list[str] = Field(default_factory=list)
    consistency_report: dict[str, Any] = Field(default_factory=dict)
    recommended_fixes: list[str] = Field(default_factory=list)


class GeneratedSite(BaseModel):
    html: str
    metadata: dict[str, Any] = Field(default_factory=dict)
    section_presence: dict[str, bool] = Field(default_factory=dict)


class RunResult(BaseModel):
    success: bool
    html_path: Optional[str] = None
    artifact_paths: list[str] = Field(default_factory=list)
    validation_report: Optional[ValidationReport] = None
    generated_site: Optional[GeneratedSite] = None
    error: Optional[str] = None
