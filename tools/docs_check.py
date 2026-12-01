#!/usr/bin/env python3
"""docs-check mínimo: actualiza índices autogenerados."""

from __future__ import annotations

import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def render_readme_index() -> str:
    docs = sorted(p.relative_to(ROOT).as_posix() for p in ROOT.glob("docs/**/*.md"))
    root_docs = [p.name for p in sorted(ROOT.glob("*.md"))]
    lines = ["## Raíz"] + [f"- `{d}`" for d in root_docs]
    lines += ["", "## docs/"] + [f"- `{d}`" for d in docs]
    return "\n".join(lines)


def update_block(path: Path, start: str, end: str, content: str, write: bool) -> bool:
    text = path.read_text(encoding="utf-8")
    if start not in text or end not in text:
        return False
    before, rest = text.split(start, 1)
    _, after = rest.split(end, 1)
    new_text = f"{before}{start}\n{content}\n{end}{after}"
    if new_text != text and write:
        path.write_text(new_text, encoding="utf-8")
    return new_text != text


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    changed = update_block(
        ROOT / "README.md",
        "<!-- docs:index:start -->",
        "<!-- docs:index:end -->",
        render_readme_index(),
        args.write,
    )
    print("docs-check:", "updated" if changed else "ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
