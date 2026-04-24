# Roy Intern Plan 04 — CLI And Orchestrator

# Technical specification by product layer
## 1. CLI layer
### Responsibilities
- accept one Google Maps place URL
- parse optional output path, debug mode, artifact mode
- initialize run session
- invoke orchestrator in one-shot headless mode
- print progress events and final artifact path

### Inputs
- `place_url: str`
- optional `--out <path>`
- optional `--debug`
- optional `--emit-artifacts`

### Outputs
- exit code
- stdout progress log
- final HTML file path
- optional artifact paths

### Failure conditions
- invalid URL
- unsupported URL shape
- output path not writable
- orchestration failure

### Interfaces
- `parse_args(argv) -> CLIConfig`
- `run(cli_config) -> int`

## 2. Orchestrator layer
### Responsibilities
- define execution phases
- manage session state and event emission
- call tools in correct order
- gate progression on confidence and validation
- decide whether run can continue with partial data
- produce final `GeneratedSite`

### Phases
1. input validation
2. place resolution
3. source discovery
4. source fetching and extraction
5. normalization and merge
6. strategy generation
7. HTML rendering
8. validation
9. output write

### Session fields
- run id
- input URL
- cli config
- source registry
- raw extraction payloads
- canonical profile
- site strategy
- rendered HTML
- validation report
- artifacts written
- event log
- retry counts
- terminal status

### Orchestrator rules
- no generation before canonical profile exists
- no final write before validation passes
- identity ambiguity blocks run
- source fetch failures are non-fatal unless they remove all usable data
- empty optional sections should be dropped, not padded

### Interfaces
- `run_session(session) -> RunResult`
- `emit(event)`
- `fail(reason, details)`

# Suggested next planning tracks
- CLI and event model spec
- implementation blueprint mapping each module to one file
- run dry-run pipeline on representative place fixtures
