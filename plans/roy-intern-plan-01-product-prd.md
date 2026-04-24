# Roy Intern Plan 01 — Product PRD

# Context
Build `Roy Intern` / `roy-intern` as greenfield product from zero code, zero existing package assumptions. Treat this as new product architecture, not repo extension. Product = single CLI tool for SMB owners: user gives one Google Maps place link, Roy Intern resolves business, enriches from multiple public/provider sources, synthesizes grounded business content, outputs one standalone HTML website file.

# Product PRD
## Product vision
`roy-intern` = headless business-site generation agent. From one Google Maps place link, builds high-quality single-page website grounded in real business data, reviews, public presence.

## Core promise
- One input: Google Maps place link
- One command: `roy-intern <google-maps-url>`
- One output: one production-ready HTML file
- Strong grounding in facts, reviews, menu/services, hours, photos, official business presence
- No dashboard, CMS, multi-step wizard needed

## Primary user
SMB owner who wants fast, polished website without manually assembling copy, assets, testimonials, menu items, SEO metadata.

## Jobs to be done
- Turn business listing into real website fast
- Reuse multi-provider data to improve completeness
- Summarize customer sentiment into persuasive copy
- Produce site uploadable anywhere as one HTML file
- Avoid inventing facts when data weak or missing

# Product scope
## In scope
- Single CLI
- Google Maps URL as primary input
- Multi-provider discovery from place link
- Public website enrichment where allowed
- Structured extraction of business facts, images, reviews, menu/services
- One-file HTML site output
- Internal provenance and validation

## Out of scope
- Dashboard / console UI
- CMS / editor UI
- Hosted publishing platform
- Multi-page site generator in first version
- Team/org management
- Billing system for initial build

# Full functional requirements
## 1. Place resolution
- Accept Google Maps URL variants
- Resolve stable business identity
- Extract business name, category, address, geo, phone, hours, rating, review count, website URL if available
- Detect identity ambiguity and stop when confidence too low

## 2. Source discovery
- Discover and match additional sources for same business
- Prefer official website and primary listing sources
- Use review or directory sources when identity match confident
- Keep source confidence and provenance per field

## 3. Structured extraction
Canonical profile should include:
- `identity`: name, category, tagline candidates
- `location`: address, geo, service area
- `contact`: phone, email, site, booking links, socials
- `hours`
- `reviews`: aggregate rating, count, representative quotes, themes, negatives
- `offerings`: menu items, services, pricing hints, specialties
- `assets`: photos, logo candidates, hero candidates, alt-text seeds
- `brand`: tone clues, differentiators, amenities, audience hints
- `seo`: city, neighborhood, category keywords, schema candidates
- `provenance`: field-level source metadata

## 4. Content strategy
Roy Intern should infer:
- customer persona
- core value proposition
- top trust signals
- best service/menu highlights
- CTA language
- local SEO angle
- section ordering for conversion

## 5. Site generation
Generate single standalone HTML file with:
- semantic HTML structure
- responsive layout
- accessible headings and alt text
- embedded CSS
- metadata tags for title/description/social preview where possible
- schema.org/local business metadata when enough structured data exists
- no lorem ipsum, no placeholder sections

## 6. Quality control
Before finalizing HTML:
- verify every factual claim grounded
- verify unsupported amenities/services not claimed
- verify identity, hours, address, contact fields consistent
- verify empty sections removed cleanly
- verify generated copy reflects source evidence, not imagination

## 7. Explainability
Alongside final HTML, architecture should support optional supporting artifacts:
- normalized business profile JSON
- extraction log / provenance summary
- generation summary
These are internal or optional outputs, but system must be designed to produce them.

# Recommended next doc
Create exact schema contract for:
- `BusinessProfile`
- `BusinessSourceCandidate`
- `SiteStrategy`
- `ValidationReport`
- `GeneratedSite`
This should come before implementation.
