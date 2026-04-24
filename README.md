# Roy Intern

`roy-intern` is a one-shot CLI scaffold for generating a grounded single-page HTML website from one Google Maps place URL.

## Current status

This repository currently contains:
- product and architecture plans under `plans/`
- sample reference repo `ml-intern/`
- initial Python scaffold for `roy-intern`

The scaffold sets up package boundaries for:
- CLI
- config
- run session state
- tool registry
- normalization
- strategy generation
- rendering
- validation
- output writing

## Install

```bash
pip install -e .
```

For tests:

```bash
pip install -e .[dev]
```

## Usage

```bash
roy-intern <google-maps-url>
```

Options:

```bash
roy-intern --help
```

## Main directories

- `src/roy_intern/cli.py` — CLI entrypoint
- `src/roy_intern/orchestrator.py` — one-shot phase runner
- `src/roy_intern/models.py` — canonical schema
- `src/roy_intern/tools/` — tool contracts and stub handlers
- `src/roy_intern/normalization/` — canonical profile merge layer
- `src/roy_intern/strategy/` — site strategy generation
- `src/roy_intern/rendering/` — HTML renderer
- `src/roy_intern/validation/` — validation layer
- `tests/` — scaffold tests

## Environment

Copy `.env.example` to `.env` when wiring real providers.


https://github.com/dppalukuri/BlackHole/tree/main/mcp-servers
