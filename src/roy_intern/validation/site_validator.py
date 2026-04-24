from __future__ import annotations

from roy_intern.models import BusinessProfile, SiteStrategy, ValidationIssue, ValidationReport


def validate_generated_site(profile: BusinessProfile, html: str, strategy: SiteStrategy) -> ValidationReport:
    issues: list[ValidationIssue] = []
    unsupported_claims: list[str] = []

    if "placeholder" in html.lower() or "lorem ipsum" in html.lower():
        issues.append(ValidationIssue(severity="blocking", message="HTML contains placeholder content"))

    business_name = profile.identity.get("name")
    if business_name and business_name not in html:
        issues.append(ValidationIssue(severity="blocking", message="Business identity missing from HTML", field_name="identity.name"))

    if not strategy.section_order:
        issues.append(ValidationIssue(severity="warning", message="Strategy has no section order"))

    passed = not any(issue.severity == "blocking" for issue in issues)
    return ValidationReport(
        passed=passed,
        issues=issues,
        unsupported_claims=unsupported_claims,
        consistency_report={"section_order": strategy.section_order},
        recommended_fixes=[] if passed else ["Re-render after removing unsupported or placeholder content"],
    )
