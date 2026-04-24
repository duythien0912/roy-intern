from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class RunEvent:
    event_type: str
    message: str
    data: dict[str, Any] = field(default_factory=dict)
