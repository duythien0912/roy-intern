from __future__ import annotations

from roy_intern.models import BusinessSourceCandidate, BusinessSourceDocument


def fetch_source_document(source: BusinessSourceCandidate) -> BusinessSourceDocument:
    return BusinessSourceDocument(
        source=source,
        content_type="text/html",
        fetched_body=None,
        fetch_status="stubbed",
        canonical_url=source.url,
        metadata={"note": "Fetch layer not implemented yet"},
    )
