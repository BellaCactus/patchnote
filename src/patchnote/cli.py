from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .diff import diff
from .formatting import format_html, format_text
from .loaders import load_config


def _parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="patchnote", description="semantic config diff -> patch notes")
    p.add_argument("old", help="old config")
    p.add_argument("new", help="new config")
    p.add_argument("--format", default=None, help="force format: json/toml/yaml/ini")
    p.add_argument("--html", default=None, help="write html diff report")
    return p


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)

    try:
        old = load_config(args.old, fmt=args.format)
        new = load_config(args.new, fmt=args.format)
    except Exception as e:
        print(f"patchnote: error loading: {e}", file=sys.stderr)
        return 2

    changes = diff(old, new)
    print(format_text(changes))

    if args.html:
        out = Path(args.html)
        out.write_text(format_html(changes, title=f"patchnote • {Path(args.old).name} → {Path(args.new).name}"), encoding="utf-8")
        print(f"\nwrote html: {out}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
