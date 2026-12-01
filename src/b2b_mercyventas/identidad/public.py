"""Interfaz pública de identidad."""

from dataclasses import dataclass


@dataclass(frozen=True)
class UserRef:
    user_id: str
    role: str


def health() -> str:
    return "identidad-ok"
