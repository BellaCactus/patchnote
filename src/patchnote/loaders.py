from __future__ import annotations

import configparser
import json
from pathlib import Path
from typing import Any


def _as_ini_dict(cp: configparser.ConfigParser) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for section in cp.sections():
        out[section] = dict(cp.items(section))
    return out


def load_config(path: str | Path, *, fmt: str | None = None) -> Any:
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(str(p))

    if fmt is None:
        fmt = p.suffix.lower().lstrip(".")

    raw = p.read_text(encoding="utf-8", errors="replace")

    if fmt == "json":
        return json.loads(raw)

    if fmt in ("toml", "tml"):
        import tomllib

        return tomllib.loads(raw)

    if fmt in ("ini", "cfg", "conf"):
        cp = configparser.ConfigParser()
        cp.read_string(raw)
        return _as_ini_dict(cp)

    if fmt in ("yaml", "yml"):
        try:
            import yaml  # type: ignore
        except Exception as e:
            raise RuntimeError("YAML support requires PyYAML. Install with: pip install patchnote[yaml]") from e
        return yaml.safe_load(raw)

    raise ValueError(f"unsupported format: {fmt}")
