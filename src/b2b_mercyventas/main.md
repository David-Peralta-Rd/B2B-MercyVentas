---
modulo: kernel
tipo: unidad
estado: activo
resumen: Entrypoint FastAPI con health/ready.
---

# main

## Qué es y por qué existe
Arranca la aplicación web local B2B-MercyVentas. Expone contratos mínimos de salud para Docker y verificación del esqueleto andante.

## Dónde vive y quién lo usa
- Archivo de código: `src/b2b_mercyventas/main.py`
- Quién lo llama: uvicorn/Docker entrypoint, tests de aceptación HTTP.
- A quién llama: `b2b_mercyventas.kernel.settings.get_settings`.

## Cómo se usa
```python
from fastapi.testclient import TestClient
from b2b_mercyventas.main import app
assert TestClient(app).get("/health").status_code == 200
```

## Cómo NO se usa
- No importar `app` para ejecutar lógica de negocio; usar casos de uso/módulos.
- No hardcodear config; leer desde `kernel.settings`.

## Contrato
- Entradas: HTTP GET `/health`, `/ready`.
- Salidas: 200 `{"status":"ok"}` / `{"status":"ready"}`.
- Errores: errores de settings/config se propagan como fallo de arranque/ready (mejorar en T02).
- Invariantes: `/health` no depende de DB externa.

## Constantes, configuración y estado
- Config por `get_settings()`. Sin estado mutable global de negocio.

## Conexiones y flujo
Cliente/Docker -> FastAPI -> `/health` responde ok; `/ready` valida settings.

## Notas de implementación
- Mantener liviano; no agregar lógica de negocio aquí.
- Al agregar routers, registrarlos explícitamente y documentar.

## Para investigar
- FastAPI lifespan, readiness real de DB/sync.