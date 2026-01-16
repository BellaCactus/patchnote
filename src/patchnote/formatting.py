from __future__ import annotations

import html
from datetime import datetime

from .diff import Change


def format_text(changes: list[Change]) -> str:
    if not changes:
        return "no changes. config is identical."

    lines: list[str] = []
    for c in changes:
        if c.kind == "added":
            lines.append(f"+ {c.path}: {c.new!r}")
        elif c.kind == "removed":
            lines.append(f"- {c.path}: {c.old!r}")
        else:
            lines.append(f"~ {c.path}: {c.old!r} -> {c.new!r}")
    return "\n".join(lines)


def format_html(changes: list[Change], *, title: str = "patchnote") -> str:
    def esc(s: str) -> str:
        return html.escape(s, quote=True)

    if not changes:
        body = "<div class='muted'>no changes. configs are identical.</div>"
    else:
        items = []
        for c in changes:
            klass = c.kind
            if c.kind == "added":
                msg = f"<span class='k'>+</span> <code>{esc(c.path)}</code> <span class='muted'>=</span> <code>{esc(repr(c.new))}</code>"
            elif c.kind == "removed":
                msg = f"<span class='k'>-</span> <code>{esc(c.path)}</code> <span class='muted'>was</span> <code>{esc(repr(c.old))}</code>"
            else:
                msg = f"<span class='k'>~</span> <code>{esc(c.path)}</code> <span class='muted'>:</span> <code>{esc(repr(c.old))}</code> <span class='muted'>→</span> <code>{esc(repr(c.new))}</code>"
            items.append(f"<li class='{klass}'>{msg}</li>")
        body = f"<ol class='list'>{''.join(items)}</ol>"

    return f"""<!doctype html>
<html lang='en'>
<head>
  <meta charset='utf-8' />
  <meta name='viewport' content='width=device-width,initial-scale=1' />
  <title>{esc(title)}</title>
  <style>
    :root{{ --bg:#070707; --panel:rgba(255,255,255,.06); --border:rgba(255,255,255,.12);
      --text:#f6f6f6; --muted:#b9b9c2; --pink:#ff78c8; --pink2:#ffb3e6; }}
    body{{ margin:0; font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; background:var(--bg); color:var(--text); }}
    .wrap{{ max-width:980px; margin:0 auto; padding:24px; }}
    .card{{ background:var(--panel); border:1px solid var(--border); border-radius:14px; padding:16px; margin:14px 0; }}
    .muted{{ color:var(--muted); }}
    code{{ color:var(--pink2); }}
    .list{{ margin:0; padding-left:22px; }}
    li{{ margin:8px 0; line-height:1.35; }}
    .k{{ color:var(--pink); font-weight:700; }}
    li.added code{{ color:#b6ffea; }}
    li.removed code{{ color:#ffb6b6; }}
    li.changed code{{ color:var(--pink2); }}
  </style>
</head>
<body>
  <div class='wrap'>
    <div class='card'>
      <h1 style='margin:0 0 8px'>{esc(title)}</h1>
      <div class='muted'>generated {datetime.now().isoformat(timespec='seconds')} • changes: {len(changes)}</div>
    </div>
    <div class='card'>
      {body}
    </div>
  </div>
</body>
</html>"""
