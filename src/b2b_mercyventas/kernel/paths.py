"""Rutas absolutas del proyecto. No componer rutas con strings fuera de aquí."""

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class ProjectPaths:
    root: Path
    src: Path
    data: Path
    db_file: Path

    @classmethod
    def from_root(cls, root: Path) -> "ProjectPaths":
        data = root / "data"
        return cls(root=root, src=root / "src", data=data, db_file=data / "b2b_mercyventas.db")


def get_paths() -> ProjectPaths:
    # src/b2b_mercyventas/kernel/paths.py -> parents[3] = repo root in dev layout
    root = Path(__file__).resolve().parents[3]
    return ProjectPaths.from_root(root)
