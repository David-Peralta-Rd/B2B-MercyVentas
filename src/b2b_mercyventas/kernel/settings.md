---
modulo: kernel
tipo: unidad
estado: activo
resumen: Settings centralizados por entorno.
---

# settings

## Qué es y por qué existe
Única fuente de configuración. Lee variables de entorno y valida tipos al arrancar.

## Dónde vive y quién lo usa
- Archivo de código: `src/b2b_mercyventas/kernel/settings.py`
- Quién lo llama: `main`, `kernel.db`, módulos que necesiten config vía API pública/kernel.
- A quién llama: `pydantic_settings.BaseSettings`.

## Cómo se usa
```python
from b2b_mercyventas.kernel.settings import get_settings
settings = get_settings()
```

## Cómo NO se usa
- No usar `os.environ` fuera de este archivo.
- No instanciar Settings disperso; usar `get_settings()`.

## Contrato
- Entradas: env vars `APP_*`, `GSHEET_*`.
- Salidas: objeto `Settings` validado e inmutable por práctica.
- Errores: ValidationError de Pydantic si tipo/valor inválido.
- Invariantes: secretos solo por env/archivo; defaults no son secretos reales.

## Constantes, configuración y estado
- Cache `lru_cache(maxsize=1)` para settings. `extra="ignore"`.

## Conexiones y flujo
.env/env -> Settings -> consumidores kernel/app.

## Notas de implementación
- Agregar nuevas claves aquí y en `src/.env.example`.
- No loguear secretos.

## Para investigar
- pydantic-settings, secretos Docker, rotación de APP_SECRET_KEY.