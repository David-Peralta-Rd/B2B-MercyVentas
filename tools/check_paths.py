#!/usr/bin/env python3
"""Verificación mínima de rutas/puertos hardcodeados fuera de kernel."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PKG = ROOT / "src" / "b2b_mercyventas"
PATTERNS = [re.compile(r"https?://"), re.compile(r"localhost:\d+")]


def main() -> int:
    errors: list[str] = []
    for py in PKG.rglob("*.py"):
        if "kernel" in py.parts:
            continue
        text = py.read_text(encoding="utf-8")
        for pat in PATTERNS:
            if pat.search(text):
                errors.append(f"posible hardcode fuera de kernel: {py.relative_to(ROOT)}")
                break
    if errors:
        for e in errors:
            print(e, file=sys.stderr)
        return 1
    print("paths: ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
