"""Conexión SQLite local (caché/auditoría)."""

from collections.abc import Iterator
from contextlib import contextmanager
from sqlite3 import Connection, connect

from b2b_mercyventas.kernel.settings import get_settings


def get_connection() -> Connection:
    settings = get_settings()
    conn = connect(settings.app_db_path)
    conn.execute("PRAGMA journal_mode=WAL;")
    conn.execute("PRAGMA foreign_keys=ON;")
    return conn


@contextmanager
def db_session() -> Iterator[Connection]:
    conn = get_connection()
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()
