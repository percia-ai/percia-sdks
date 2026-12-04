"""Which engine a watch runs. The API tells accounts with engine access in the watch they read (``engine``: the line id,
``standard`` for the default; ``engineRunning``: the engine that runs it now). Everyone else's watch has neither."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping, Optional


@dataclass(frozen=True)
class EngineInfo:
    """``line``: the engine line the watch is on (``preview-211``, ``standard``). ``running``: what names the engine that
    judges it now (``preview-211``, ``standard``, ``other``). ``release``: the engine release id that runs it
    (``v2-0.12.0``), the value to record for a benchmark. Any of them is ``None`` when the API did not send it."""

    line: Optional[str]
    running: Optional[str]
    release: Optional[str]


def _field(watch: Any, name: str) -> Any:
    if isinstance(watch, Mapping):
        return watch.get(name)
    extra = getattr(watch, "additional_properties", None)
    if isinstance(extra, Mapping) and name in extra:
        return extra[name]
    return getattr(watch, name, None)


def engine_of(watch: Any) -> Optional[EngineInfo]:
    """The engine of a watch returned by ``client.watches.create/get/list/update`` (a generated model or a plain dict).
    ``None`` when the API sent no engine fields (an account without engine access)."""
    line = _field(watch, "engine")
    running = _field(watch, "engineRunning") or _field(watch, "engine_running")
    if line is None and not running:
        return None
    r = running if isinstance(running, Mapping) else getattr(running, "additional_properties", None) or {}
    return EngineInfo(line=line, running=r.get("engine"), release=r.get("release"))
