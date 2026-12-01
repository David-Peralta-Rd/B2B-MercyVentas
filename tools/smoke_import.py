#!/usr/bin/env python3
"""Humo de importación del paquete."""

from __future__ import annotations

import importlib
import pkgutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))


def main() -> int:
    import b2b_mercyventas  # noqa: F401

    pkg_path = SRC / "b2b_mercyventas"
    for mod in pkgutil.walk_packages([str(pkg_path)], prefix="b2b_mercyventas."):
        importlib.import_module(mod.name)
    print("smoke-import: ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
