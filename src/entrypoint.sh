#!/usr/bin/env sh
set -eu

# Entrypoint unico para dev/prod. Termina en exec.
if [ "${1:-}" = "" ]; then
  set -- uv run uvicorn b2b_mercyventas.main:app --host 0.0.0.0 --port "${APP_PORT:-8000}"
fi

exec "$@"
