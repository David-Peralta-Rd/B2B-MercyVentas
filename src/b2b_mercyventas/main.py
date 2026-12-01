"""FastAPI application entrypoint."""

from fastapi import FastAPI

from b2b_mercyventas.kernel.settings import get_settings

app = FastAPI(title="B2B-MercyVentas", version="0.1.0")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/ready")
def ready() -> dict[str, str]:
    settings = get_settings()
    _ = settings.app_db_path
    return {"status": "ready"}
