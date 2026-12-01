#!/usr/bin/env python3
"""Verificación mínima de arquitectura modular."""

from __future__ import annotations

import ast
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PKG = ROOT / "src" / "b2b_mercyventas"
FORBIDDEN = {"utils", "helpers", "common"}


def module_dirs() -> list[Path]:
    if not PKG.exists():
        return []
    return [p for p in PKG.iterdir() if p.is_dir() and (p / "__init__.py").exists() and p.name != "__pycache__"]


def main() -> int:
    errors: list[str] = []
    for part in PKG.rglob("*"):
        if part.is_dir() and part.name in FORBIDDEN:
            errors.append(f"directorio prohibido: {part.relative_to(ROOT)}")
    mods = [p.name for p in module_dirs() if p.name != "kernel"]
    for m in mods:
        pub = PKG / m / "public.py"
        if not pub.exists():
            errors.append(f"falta interfaz pública: {pub.relative_to(ROOT)}")
    # simple import boundary check: modules should not import other modules internals
    for py in PKG.rglob("*.py"):
        rel = py.relative_to(PKG)
        parts = rel.parts
        if len(parts) < 2:
            continue
        src_mod = parts[0]
        if src_mod == "kernel":
            continue
        try:
            tree = ast.parse(py.read_text(encoding="utf-8"))
        except SyntaxError as e:
            errors.append(f"syntax error {py.relative_to(ROOT)}: {e}")
            continue
        for node in ast.walk(tree):
            if isinstance(node, ast.ImportFrom) and node.module:
                mod = node.module
                if mod.startswith("b2b_mercyventas."):
                    segs = mod.split(".")
                    if len(segs) >= 3:
                        target = segs[1]
                        if target not in {src_mod, "kernel"} and segs[2] != "public":
                            errors.append(f"import interno cruzado: {py.relative_to(ROOT)} -> {mod}")
    if errors:
        for e in errors:
            print(e, file=sys.stderr)
        return 1
    print("architecture: ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
