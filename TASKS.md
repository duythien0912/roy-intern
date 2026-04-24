# Roy Intern Task List

## Foundation
- [x] Create package root files: `pyproject.toml`, `README.md`, `.env.example`
- [x] Create `src/roy_intern/` package scaffold
- [x] Add CLI entrypoint in `src/roy_intern/cli.py`
- [x] Add config layer in `src/roy_intern/config.py`
- [x] Add canonical models in `src/roy_intern/models.py`
- [x] Add run session state in `src/roy_intern/session.py`
- [x] Add typed event model in `src/roy_intern/events.py`
- [x] Add one-shot orchestrator in `src/roy_intern/orchestrator.py`
- [x] Add output writer in `src/roy_intern/writer.py`

## Tool layer
- [x] Add `ToolSpec` and `ToolRegistry` in `src/roy_intern/tools/base.py`
- [x] Scaffold `resolve_google_place`
- [x] Scaffold `discover_business_sources`
- [x] Scaffold `fetch_source_document`
- [x] Scaffold `extract_official_website_profile`
- [x] Scaffold `extract_reviews`
- [x] Scaffold `extract_menu_or_services`
- [x] Scaffold `extract_images`
- [x] Wire tool registry in `src/roy_intern/tools/__init__.py`

## Data pipeline
- [x] Implement scaffold `normalize_business_profile`
- [x] Implement scaffold `generate_site_strategy`
- [x] Implement scaffold `render_html_site`
- [x] Implement scaffold `validate_generated_site`
- [x] Enforce orchestrator phase order
- [x] Block write on validation failure
- [x] Block run on low identity confidence
- [ ] Drop empty optional sections cleanly in renderer

## Prompts and artifacts
- [x] Add `src/roy_intern/prompts/strategy.yaml`
- [x] Add `src/roy_intern/prompts/render.yaml`
- [x] Add `src/roy_intern/prompts/validate.yaml`
- [x] Support optional JSON artifact output

## CLI behavior
- [x] Parse `place_url`
- [x] Parse `--out`
- [x] Parse `--debug`
- [x] Parse `--emit-artifacts`
- [x] Print progress events
- [x] Return non-zero on failure

## Verification
- [x] Add CLI parser test
- [x] Add invalid URL test
- [x] Add model instantiation test
- [x] Add normalization test
- [x] Add renderer test
- [x] Add validator test
- [x] Run `roy-intern --help`
- [x] Run invalid URL check
- [x] Run smoke test with sample Google Maps URL
- [x] Verify output HTML write
- [x] Verify artifact file writes

## Next implementation work

### Phase 1 — Exact schema contract
- [ ] Split `BusinessProfile` into exact submodels for identity, location, contact, hours, reviews, offerings, assets, brand, SEO
- [ ] Add explicit confidence fields where model currently uses loose dicts
- [ ] Add provenance structure per major field group
- [ ] Add `BusinessConflict` shape for contradictory values across sources
- [ ] Add `RunResult` shape for failure reason, artifact paths, validation payload
- [ ] Replace generic `dict[str, Any]` fields with typed models where stable enough
- [ ] Update normalization, strategy, renderer, validator signatures to use refined schema
- [ ] Update tests to validate exact schema behavior

### Phase 2 — Place resolution and source discovery
- [ ] Choose first real place/provider source behind Google Maps resolver
- [ ] Parse Google Maps URL variants robustly
- [ ] Resolve stable business identity from place link
- [ ] Extract business name, category, address, geo, phone, hours, rating, review count, website URL
- [ ] Score identity confidence and block low-confidence resolution
- [ ] Discover official site from place seed when provider returns one
- [ ] Discover additional source candidates: menu, booking, review, social, alternative listing
- [ ] Add source matching signals for exact name, phone, address, geo, category, domain ownership
- [ ] Filter out low-confidence mismatches
- [ ] Add tests for multiple Google Maps URL shapes and ambiguity cases

### Phase 3 — Fetch and extraction layer
- [ ] Replace stub fetch layer with real HTTP retrieval
- [ ] Add safe request headers and timeout policy
- [ ] Handle redirect normalization and canonical URL capture
- [ ] Reject unsupported content types cleanly
- [ ] Add HTML sanitization before extraction
- [ ] Implement official website extraction for about text, contacts, booking links, amenities, differentiators
- [ ] Implement review extraction for aggregate rating, review count, themes, quote candidates
- [ ] Enforce rule: fake quotes forbidden, only direct quotes if source text exists
- [ ] Implement offerings/menu extraction with category grouping and price hints
- [ ] Implement image extraction with candidate role: logo, hero, gallery, fallback
- [ ] Prefer official assets where ownership confidence high
- [ ] Record provenance on every extracted field
- [ ] Add fixture tests for weak website, no reviews, sparse menu, blocked fetch cases

### Phase 4 — Normalization and merge logic
- [ ] Merge place seed and extracted payloads into one canonical `BusinessProfile`
- [ ] Add deterministic merge rules per field type
- [ ] Prefer provider/listing data for structured listing fields
- [ ] Prefer official site for self-description and brand claims
- [ ] Prefer reviews for sentiment and trust themes
- [ ] Keep contradictions internally instead of flattening them away
- [ ] Choose outward-facing value by highest confidence
- [ ] Omit unresolved weak fields from outward profile
- [ ] Compute completeness score from canonical profile coverage
- [ ] Emit conflict report for downstream strategy and validation
- [ ] Add tests for disagreement cases: phone mismatch, hours mismatch, address mismatch, service mismatch

### Phase 5 — Strategy generation
- [ ] Turn canonical profile into structured `SiteStrategy`
- [ ] Rank sections by evidence strength and conversion value
- [ ] Choose hero angle from grounded facts only
- [ ] Derive trust signals from reviews, ratings, years, official presence when supported
- [ ] Build CTA copy from service/contact availability
- [ ] Collapse to fewer sections when profile completeness is low
- [ ] Avoid exposing weak facts in hero and CTA
- [ ] Produce structured content blocks instead of raw prose blob
- [ ] Add SEO framing grounded in location and category
- [ ] Add tests for rich-data vs sparse-data strategy outputs

### Phase 6 — Renderer quality
- [ ] Improve renderer to remove empty optional sections cleanly
- [ ] Remove empty contact rows when phone, address, or website missing
- [ ] Render services section only when offerings exist
- [ ] Render reviews/trust sections only when evidence exists
- [ ] Add metadata tags for title and description
- [ ] Add schema.org local business JSON-LD when structured data sufficient
- [ ] Keep output semantic, responsive, single-file, embedded CSS only
- [ ] Avoid placeholders and unsupported claims in final HTML
- [ ] Add tests for sparse profiles, rich profiles, and no-offerings cases

### Phase 7 — Validator hardening
- [ ] Expand validator with unsupported factual claim detection
- [ ] Check identity consistency between HTML and canonical profile
- [ ] Check contact consistency: phone, website, email
- [ ] Check hours consistency when hours exist
- [ ] Check address consistency when address exists
- [ ] Check quote validity against extracted review text
- [ ] Detect empty or broken sections after render
- [ ] Classify issues into blocking, warning, info
- [ ] Return recommended fixes for re-render loop
- [ ] Add tests for contradiction, fake quote, empty section, and unsupported-claim cases

### Phase 8 — Orchestrator resilience
- [ ] Add retry policy for fetch and provider failures
- [ ] Keep source fetch failures non-fatal unless all usable data lost
- [ ] Persist raw extraction payloads in session for debugging
- [ ] Emit richer event payloads per phase
- [ ] Add terminal failure reasons with exact phase name
- [ ] Ensure renderer never runs before canonical profile exists
- [ ] Ensure writer never runs before validator pass
- [ ] Add debug mode artifact emission controls
- [ ] Add smoke tests for partial-data fallback path

### Phase 9 — Fixtures, testing, and sample coverage
- [ ] Create fixture set for representative SMB categories
- [ ] Add restaurant/cafe fixture
- [ ] Add salon/barbershop fixture
- [ ] Add clinic/service business fixture
- [ ] Add sparse-data business fixture
- [ ] Add ambiguous-identity fixture
- [ ] Add end-to-end tests from place URL input to HTML artifact output
- [ ] Snapshot HTML outputs for regression checks
- [ ] Validate artifact JSON shapes in tests
- [ ] Add golden-path and degraded-path test matrix

### Phase 10 — Packaging and developer workflow
- [ ] Reconcile declared Python version with actual target runtime
- [ ] Decide whether project should require Python 3.11+ or stay 3.9-compatible
- [ ] Add makefile or script shortcuts for test and smoke runs
- [ ] Document provider/env setup in `README.md`
- [ ] Document current limitations of scaffold vs production implementation
- [ ] Add sample command lines for debug and artifact mode
- [ ] Add CI-ready test command set
- [ ] Add lint/type-check setup if needed after schema stabilizes

### Phase 11 — Nice-to-have after core path works
- [ ] Add prompt packs for extraction, strategy, render, validation phases
- [ ] Evaluate deterministic-template-only vs hybrid render approach
- [ ] Add image alt-text generation grounded in extracted source context
- [ ] Add section-specific copy tuning for different SMB categories
- [ ] Add regeneration path from saved normalized profile without refetch
- [ ] Add artifact viewer/debug summary for inspection during development
- [ ] Add benchmarking for output quality across category fixtures
- [ ] Add confidence threshold tuning based on fixture results
