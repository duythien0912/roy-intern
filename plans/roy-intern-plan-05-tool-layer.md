# Roy Intern Plan 05 — Tool Layer

# Technical specification by product layer
## 3. Tool layer
### Global tool contract
Each tool must define:
- name
- purpose
- input schema
- output schema
- failure modes
- confidence semantics if relevant
- provenance payload if relevant

Tool outputs must be structured objects, never raw prose blobs, except debug logs.

### 3.1 `resolve_google_place`
#### Purpose
Resolve Google Maps URL into canonical place seed.

#### Input
- `place_url: str`

#### Output
- normalized URL
- provider place identifier if derivable
- business name
- category
- address
- coordinates
- phone
- hours
- rating
- review count
- website URL if present
- initial confidence score
- source metadata

#### Failure modes
- URL invalid
- URL not place
- redirect cannot be resolved safely
- provider response missing core identity
- identity confidence below threshold

#### Notes
This tool is root of trust for run.

### 3.2 `discover_business_sources`
#### Purpose
Find additional sources tied to same business.

#### Input
- canonical place seed
- optional website URL
- name/address/phone/geo hints

#### Output
- list of `BusinessSourceCandidate`
- source type per candidate:
  - official website
  - menu page
  - booking/order page
  - review directory
  - social page
  - alternative listing provider
- match confidence
- match rationale

#### Matching signals
- exact/near-exact business name
- phone match
- address similarity
- domain ownership signal
- geographic consistency
- category consistency

#### Failure modes
- no additional sources found
- only low-confidence sources found

### 3.3 `fetch_source_document`
#### Purpose
Retrieve raw content from one source candidate.

#### Input
- source candidate

#### Output
- fetched body
- content type
- status code / fetch status
- canonical URL after redirects
- fetch metadata

#### Failure modes
- timeout
- blocked access
- unsupported content type
- fetch denied

#### Rules
- never pass raw fetched HTML directly into final generator without extraction
- sanitize content before downstream parsing

### 3.4 `extract_official_website_profile`
#### Purpose
Extract self-described business facts and brand signals from official website.

#### Input
- fetched website/page documents

#### Output
- about text candidates
- service/menu candidates
- booking/contact links
- emails/phones if present
- brand tone clues
- amenities or differentiators
- image candidates
- provenance per extracted field

#### Failure modes
- weak or template-only website
- no usable business content

### 3.5 `extract_reviews`
#### Purpose
Extract customer sentiment from review-bearing sources.

#### Input
- source documents or provider payloads with reviews

#### Output
- aggregate rating if available
- total review count if available
- representative quote candidates
- positive themes
- negative themes
- repeated keywords
- confidence and provenance

#### Rules
- direct quotes only if explicit source text exists
- synthetic theme summaries allowed, fake quotes forbidden

#### Failure modes
- reviews unavailable
- review body missing
- low sample size

### 3.6 `extract_menu_or_services`
#### Purpose
Extract structured offerings.

#### Input
- source documents
- official site pages
- menu pages
- provider menu payloads

#### Output
- list of offerings/services/menu items
- description candidates
- category grouping
- price hints if present
- specialty/popularity hints if present
- provenance

#### Failure modes
- menu inaccessible
- services too vague
- conflicting offerings across sources

### 3.7 `extract_images`
#### Purpose
Identify and rank visual assets for hero/gallery usage.

#### Input
- source documents
- media URLs
- provider image payloads

#### Output
- image candidates
- source URL
- candidate role:
  - logo
  - hero
  - gallery
  - fallback
- caption candidates
- alt-text seeds
- confidence and provenance

#### Rules
- prefer official assets when available
- mark uncertain ownership/use cases internally
