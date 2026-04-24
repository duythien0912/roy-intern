from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import List, Optional

from roy_intern.config import load_config
from roy_intern.orchestrator import run_session
from roy_intern.session import RunSession


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="roy-intern", description="Generate grounded single-page HTML from one Google Maps URL")
    parser.add_argument("place_url", help="Google Maps place URL")
    parser.add_argument("--out", dest="output_path", help="Output HTML path")
    parser.add_argument("--debug", action="store_true", help="Enable debug mode")
    parser.add_argument("--emit-artifacts", action="store_true", help="Write optional JSON artifacts")
    return parser


def _derive_output_path(input_url: str, explicit_output: Optional[str], default_dir: Path) -> Path:
    if explicit_output:
        return Path(explicit_output)
    slug = input_url.rstrip("/").split("/")[-1] or "business"
    filename = f"{slug.replace('+', '-').replace(' ', '-').lower()}.html"
    return default_dir / filename


def main(argv: Optional[List[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    config = load_config()
    output_path = _derive_output_path(args.place_url, args.output_path, config.default_output_dir)

    session = RunSession(
        input_url=args.place_url,
        config=config,
        output_path=output_path,
        emit_artifacts=args.emit_artifacts or config.emit_artifacts_default,
        debug=args.debug or config.debug_default,
    )
    result = run_session(session)

    for event in session.event_log:
        print(f"[{event.event_type}] {event.message}")

    if result.success:
        print(result.html_path)
        return 0

    print(result.error or "Run failed", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
