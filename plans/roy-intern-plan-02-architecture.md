# Roy Intern Plan 02 — Architecture

# Architecture lessons to carry into design
## Runtime separation
Keep CLI, orchestration, tools, session state, prompts, rendering, validation in separate layers. CLI should only parse input and kick off one-shot flow. Orchestrator should own loop, not UI.

## Event-driven execution
Use event queue style logging so headless output and future UI can consume same execution stream. Emit structured events for acquisition, extraction, validation, output steps.

## Tool registry pattern
Keep every capability behind tool interface with name, schema, handler. Register built-in tools first, then optional external tools. Let orchestrator dispatch tool calls through one router.

## Session state object
Maintain one session object with:
- run id
- input URL
- canonical profile
- selected provider/source candidates
- validation state
- output paths
- retries / cancellation flags
- per-run logs
This makes system easier to resume, debug, harden later.

## Canonical schema first
Normalize all raw source data into one canonical profile before generating copy or HTML. Never generate from raw payloads directly.

## Prompt separation
Keep separate prompts for:
- source extraction
- review synthesis
- content strategy
- HTML rendering
- validation
One giant prompt rots fast; phase-specific prompts keep behavior tight.

## Conservative merge
When multiple sources disagree:
- preserve provenance
- choose highest-confidence field
- do not merge into invented averages
- prefer omission over hallucination

## Validation gate before writeout
Final HTML should not be written until grounding checks pass. Validator compares generated content against canonical profile and blocks unsupported claims.

## Headless one-shot mode
Product should be optimized for one-shot execution:
- no wizard
- no dashboard dependency
- no back-and-forth unless identity ambiguous or critical data missing
- output one finished artifact

## Artifact-first design
Even if user-facing output is one HTML file, internally preserve structured artifacts. That enables debugging, regeneration, future features without redesigning pipeline.

# Greenfield architecture
## Recommended product layers
1. **CLI layer**
   - parse input URL
   - parse output path
   - choose debug vs normal mode
   - run one-shot headless workflow

2. **Orchestrator layer**
   - manage end-to-end phases
   - handle retries and fallbacks
   - emit logs/events
   - manage quality gates before output

3. **Tool layer**
   - place resolution
   - source discovery
   - web fetch/extraction
   - review extraction
   - menu/service extraction
   - image extraction
   - validation
   - HTML rendering support

4. **Canonical schema layer**
   - normalize raw source payloads
   - track provenance per field
   - merge conflicting facts conservatively

5. **Strategy layer**
   - infer page structure and messaging
   - derive conversion angle from evidence
   - choose CTA and section order

6. **Renderer layer**
   - transform structured plan into one HTML file
   - ensure valid markup and mobile-friendly CSS

7. **Validator layer**
   - compare generated HTML against canonical profile
   - flag unsupported claims
   - ensure output completeness

# Product design principles
- Single-command UX
- Facts first, copy second, HTML last
- Multi-source enrichment, conservative merging
- Provenance-aware normalization
- Prefer omission over hallucination
- Stop on ambiguous identity
- Degrade gracefully when sources sparse
- One-file output must still feel premium
- Keep all behavior explainable via artifacts
- Make headless path identical to future UI path except renderer

# Data model decisions
## Canonical objects
- `BusinessIdentity`
- `BusinessLocation`
- `BusinessContact`
- `BusinessHours`
- `BusinessReviewSummary`
- `BusinessOffering`
- `BusinessAsset`
- `BusinessSource`
- `BusinessProfile`
- `SiteSectionPlan`
- `GeneratedSite`

## Merge rules
- Structured listing fields: prefer provider/API with highest confidence
- Self-description: prefer official website
- Social proof: derive from reviews, not marketing copy
- Visual assets: prefer owned/official assets when available
- Contradictions: preserve internally, choose highest-confidence output, log conflict

# Prompt strategy
## System prompt
Should enforce:
- do not invent business facts
- extract structure before generation
- use multiple sources conservatively
- if identity ambiguous, stop
- if menu/services missing, do not fabricate
- use reviews for themes, not fake quotes
- generate output only after normalization and validation

## Source-analysis prompt
Should instruct model to:
- identify source type
- extract structured facts only
- mark confidence and provenance
- detect contradictions across sources
- prefer official site for self-description, provider pages for listing data, reviews for sentiment

## Site-strategy prompt
Should decide:
- section order
- hero angle
- top trust signals
- top offerings
- CTA strategy
- local SEO terms grounded in location/category

## HTML-generation prompt
Should produce:
- valid semantic single-file HTML
- embedded styles
- mobile-friendly layout
- no unsupported claims
- no placeholder text

## Validation prompt
Should inspect generated HTML against normalized profile and flag unsupported statements.

# End-to-end product flow
1. User runs `roy-intern <maps-url>`
2. CLI validates URL
3. Place resolver gets canonical business identity
4. Source discovery finds official site and matching public/provider pages
5. Extractors pull facts, media, reviews, menu/services
6. Normalizer merges into one canonical profile with provenance
7. Strategy generator builds content structure
8. Renderer emits HTML
9. Validator checks grounding and completeness
10. Writer saves one HTML file plus optional internal artifacts
