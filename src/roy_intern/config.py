from __future__ import annotations

import os
from pathlib import Path
from typing import Optional

from dotenv import load_dotenv
from pydantic import BaseModel, Field

_PROJECT_ROOT = Path(__file__).resolve().parents[2]


class Config(BaseModel):
    default_output_dir: Path = Field(default=Path("outputs"))
    emit_artifacts_default: bool = False
    debug_default: bool = False
    place_provider: Optional[str] = None
    place_api_key: Optional[str] = None
    fetch_user_agent: str = "roy-intern/0.1.0"
    model_name: Optional[str] = None


def _env_flag(name: str, default: bool) -> bool:
    raw = os.getenv(name)
    if raw is None:
        return default
    return raw.strip().lower() in {"1", "true", "yes", "on"}


def load_config() -> Config:
    load_dotenv(_PROJECT_ROOT / ".env")
    load_dotenv(override=False)

    return Config(
        default_output_dir=Path(os.getenv("ROY_INTERN_DEFAULT_OUTPUT_DIR", "outputs")),
        emit_artifacts_default=_env_flag("ROY_INTERN_EMIT_ARTIFACTS", False),
        debug_default=_env_flag("ROY_INTERN_DEBUG", False),
        place_provider=os.getenv("ROY_INTERN_PLACE_PROVIDER") or None,
        place_api_key=os.getenv("ROY_INTERN_PLACE_API_KEY") or None,
        fetch_user_agent=os.getenv("ROY_INTERN_FETCH_USER_AGENT", "roy-intern/0.1.0"),
        model_name=os.getenv("ROY_INTERN_MODEL") or None,
    )
