# Roy Intern Plan 03 — Build And Packaging

# Packaging plan
Greenfield assumption: no existing package or files.

Recommended starting structure:
- `pyproject.toml`
- `src/roy_intern/`
- `src/roy_intern/cli.py`
- `src/roy_intern/config.py`
- `src/roy_intern/models.py`
- `src/roy_intern/orchestrator.py`
- `src/roy_intern/tools/`
- `src/roy_intern/prompts/`
- `src/roy_intern/rendering/`
- `src/roy_intern/validation/`
- `tests/`

# Why this shape
This keeps CLI, orchestration, tools, prompts, rendering, validation separated from day one.

# Build phases
## Phase 1 — Foundation
- Create package skeleton
- Add CLI entrypoint `roy-intern`
- Add config/env loading
- Define canonical models
- Add logging and result artifacts

## Phase 2 — Acquisition
- Implement Google Maps URL parsing and place resolution
- Implement multi-provider source discovery
- Implement official website fetch and page extraction
- Implement review/menu/photo extraction interfaces

## Phase 3 — Intelligence
- Implement normalization and merge logic
- Implement source confidence scoring
- Implement strategy prompts and content planning
- Implement review-theme and service-summary synthesis

## Phase 4 — Output
- Implement HTML renderer
- Implement metadata/schema generation
- Implement validation and fact grounding checks
- Save one HTML artifact and optional internal JSON artifacts

## Phase 5 — Hardening
- Add retry/error policies
- Add fixture-based tests for representative SMB categories
- Add partial-data fallback behavior
- Tune prompts and renderer for output quality consistency

# Critical files to create
- `pyproject.toml`
- `src/roy_intern/__init__.py`
- `src/roy_intern/cli.py`
- `src/roy_intern/config.py`
- `src/roy_intern/models.py`
- `src/roy_intern/orchestrator.py`
- `src/roy_intern/tools/*.py`
- `src/roy_intern/prompts/*.yaml`
- `src/roy_intern/rendering/html_renderer.py`
- `src/roy_intern/validation/site_validator.py`
- `tests/*.py`

# Verification
- Run CLI with real or fixture-backed Google Maps URLs
- Verify identity resolution and multi-source matching
- Verify normalized profile preserves provenance
- Verify generated HTML valid and responsive
- Verify unsupported claims removed or blocked
- Verify missing reviews/menu/photos degrade sections cleanly
- Add automated tests for URL parsing, source matching, normalization, site planning, HTML generation

# Open implementation choices
- Which place provider/API to support first behind Google Maps resolver
- Whether provider enrichment beyond official site is first-class or fallback-only
- Whether HTML generation is template-first, LLM-assisted, or hybrid

# Recommended approach
Use hybrid architecture:
- deterministic extraction + normalization for facts
- prompt-driven strategy and copy for marketing quality
- deterministic renderer for final HTML skeleton

That gives `roy-intern` strong structure: extract, normalize, validate, render, then output.
