from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable


ToolHandler = Callable[..., Any]


@dataclass
class ToolSpec:
    name: str
    description: str
    handler: ToolHandler


class ToolRegistry:
    def __init__(self) -> None:
        self._tools: dict[str, ToolSpec] = {}

    def register(self, tool: ToolSpec) -> None:
        self._tools[tool.name] = tool

    def call(self, name: str, *args: Any, **kwargs: Any) -> Any:
        tool = self._tools[name]
        return tool.handler(*args, **kwargs)

    def names(self) -> list[str]:
        return list(self._tools)
