from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class Change:
    kind: str  # added/removed/changed
    path: str
    old: Any | None
    new: Any | None


def _is_primitive(x: Any) -> bool:
    return x is None or isinstance(x, (str, int, float, bool))


def diff(old: Any, new: Any, *, prefix: str = "") -> list[Change]:
    out: list[Change] = []

    if _is_primitive(old) and _is_primitive(new):
        if old != new:
            out.append(Change("changed", prefix or "(root)", old, new))
        return out

    if isinstance(old, dict) and isinstance(new, dict):
        okeys = set(old.keys())
        nkeys = set(new.keys())

        for k in sorted(nkeys - okeys):
            out.append(Change("added", _join(prefix, str(k)), None, new[k]))
        for k in sorted(okeys - nkeys):
            out.append(Change("removed", _join(prefix, str(k)), old[k], None))
        for k in sorted(okeys & nkeys):
            out.extend(diff(old[k], new[k], prefix=_join(prefix, str(k))))
        return out

    if isinstance(old, list) and isinstance(new, list):
        # v1: simple list diff: report if unequal; include tiny preview
        if old != new:
            out.append(Change("changed", prefix or "(root)", _preview(old), _preview(new)))
        return out

    # type mismatch or complex object: report as changed
    if old != new:
        out.append(Change("changed", prefix or "(root)", _preview(old), _preview(new)))

    return out


def _join(prefix: str, key: str) -> str:
    if not prefix:
        return key
    # bracket keys that look like they need escaping
    if any(c in key for c in ".[] "):
        return f"{prefix}[{key!r}]"
    return f"{prefix}.{key}"


def _preview(x: Any, limit: int = 240) -> str:
    s = repr(x)
    return s if len(s) <= limit else s[: limit - 1] + "…"
