# Roy Intern Plan 06 — Normalization, Strategy, Rendering, Validation

# Technical specification by product layer
## 3.8 `normalize_business_profile`
### Purpose
Merge all extraction outputs into canonical `BusinessProfile`.

### Input
- place seed
- extracted fields from all tools

### Output
- canonical business profile
- field-level provenance map
- conflict report
- completeness score

### Rules
- one canonical output object
- preserve unresolved conflicts internally
- choose highest-confidence field for outward profile
- omit unsupported fields

### Failure modes
- insufficient identity confidence
- too little usable data for safe generation

## 3.9 `generate_site_strategy`
### Purpose
Turn canonical profile into section plan and messaging strategy.

### Input
- canonical business profile

### Output
- hero angle
- value proposition
- CTA copy
- top trust signals
- section order
- content blocks for services/reviews/about/contact
- SEO framing

### Rules
- every strategic claim must trace back to profile evidence
- if evidence sparse, keep structure simpler

## 3.10 `render_html_site`
### Purpose
Generate final single-file HTML from profile + strategy.

### Input
- canonical business profile
- site strategy

### Output
- html string
- render metadata
- section presence map

### Rules
- output semantic HTML
- embedded CSS only
- mobile-friendly layout
- no placeholders
- no unsupported claims

## 3.11 `validate_generated_site`
### Purpose
Check final HTML against profile and product rules.

### Input
- canonical business profile
- html output
- site strategy

### Output
- validation pass/fail
- issue list by severity
- unsupported claim list
- consistency report
- recommended fixes if re-render needed

### Blocking issues
- unsupported factual claim
- identity contradiction
- contact/hours/address contradiction
- fake quote
- empty broken sections

## 3.12 `write_output_artifacts`
### Purpose
Persist final outputs.

### Input
- html output
- optional artifacts
- target path config

### Output
- written file paths
- write status

### Failure modes
- path invalid
- write denied
- disk error

## 4. Canonical schema layer
### Main models
- `BusinessSourceCandidate`
- `BusinessSourceDocument`
- `BusinessConflict`
- `BusinessProfile`
- `SiteStrategy`
- `ValidationReport`
- `GeneratedSite`
- `RunResult`

### Schema requirements
- every important field carries provenance or confidence
- optional fields remain nullable, not invented
- mergeable lists have deterministic dedupe rules

## 5. Strategy layer
### Responsibilities
- convert canonical facts into page plan
- rank sections by evidence and conversion value
- derive hero/CTA/trust/service hierarchy
- produce structured content blocks, not final HTML directly

### Inputs
- canonical profile
- completeness score
- conflict report

### Outputs
- `SiteStrategy`
- ordered section list
- section-specific copy payloads

### Rules
- when completeness low, collapse site to fewer stronger sections
- do not expose weak facts in hero or CTA

## 6. Renderer layer
### Responsibilities
- turn strategy object into single-file HTML
- implement layout, responsive rules, typography, spacing, CTA styling
- embed metadata and structured data

### Renderer approach
- deterministic template shell
- variable content slots from strategy layer
- optional micro-formatting helpers for lists, reviews, menu, FAQ

### Output contract
- full HTML document string
- no external runtime dependencies required for rendering final file

## 7. Validator layer
### Responsibilities
- scan rendered HTML vs canonical profile
- classify issues into blocking/non-blocking
- support re-render loop if needed

### Severity classes
- `blocking`
- `warning`
- `info`

### Validation checks
- claim grounding
- identity consistency
- contact consistency
- hours consistency
- quote validity
- metadata completeness
- empty section detection

# Suggested next planning tracks
- full canonical schema spec with exact fields/types
- source confidence and merge algorithm spec
- prompt pack spec for each generation phase
- HTML contract spec section-by-section
- test fixture matrix for SMB categories

# Verification
- inspect each tool output independently
- inspect normalized profile and conflict report
- verify renderer never writes before validator pass
- verify output file contains only grounded claims and no placeholders
- verify sparse-data cases still yield acceptable compact HTML
- add tests for each tool contract and end-to-end one-shot generation path

# Open implementation choices
- which place/provider API is first root source
- which external source classes are allowed in first release
- whether HTML renderer is pure template or hybrid with final LLM refinement
- whether artifacts are emitted by default or debug-only
- exact confidence threshold that blocks identity resolution or final generation
