# Arquitectura — B2B-MercyVentas

## Contexto y contenedores
```mermaid
graph TD
  U[Usuario familiar\nNavegador localhost] --> W[Web App local\nFastAPI + UI]
  W --> A[Application/Domain]
  A --> DB[(SQLite local\ncaché + auditoría)]
  A --> ML[Pronóstico ML local\nscikit-learn]
  A --> S[Adaptador sync_gsheet]
  S --> G[(Google Sheets\nGoogle Drive\nfuente grupal en línea)]
```

## Mapa de módulos
<!-- modules -->
- `kernel` — base — sin dependencias de negocio. Settings, paths, db, logging, errores, tiempo, ids.
- `identidad` — base — depende: `kernel`. Usuarios, roles, auth, autorización.
- `catalogo` — base — depende: `kernel`, `identidad` (authz). Categorías y productos.
- `inventario` — feature — depende: `kernel`, `identidad`, `catalogo`. Stock y movimientos.
- `comercio` — feature — depende: `kernel`, `identidad`, `catalogo`, `inventario`. Compras, ventas, costos.
- `ganancias` — feature — depende: `kernel`, `identidad`, `catalogo`, `comercio`. Cálculo/reportes de ganancia y COGS.
- `pronostico` — feature — depende: `kernel`, `identidad`, `catalogo`, `comercio`, `ganancias`. ML probabilidad de crecimiento.
- `sync_gsheet` — feature/integración — depende: `kernel`, `identidad`, `catalogo`, `inventario`, `comercio`. Adaptador Google Sheets, sync, auditoría.

Grafo acíclico: sync_gsheet es adaptador de integración; no lo importan módulos de dominio. Dominio expone puertos/repos; sync usa interfaces públicas.

## Reglas de capas y datos
- `interface -> application -> domain`; `infrastructure` implementa puertos.
- Interfaz pública única por módulo: `public.py`.
- Cada módulo es dueño de sus tablas locales; referencia por id, nunca FK cross-módulo en DB.
- Google Sheets es fuente grupal en línea; SQLite local es caché operativa/auditoría. Sync auditado, LWW inicial.
- Contratos y rutas desde `kernel/settings.py` y `kernel/paths.py`.

## Esqueleto andante
Rebanada vertical mínima: endpoint `/health` + `/ready`, creación de categoría/producto en `catalogo` con persistencia SQLite, prueba por capa, Docker dev/prod levantando, smoke de importación.

## Evolución prevista
| Señal medible | Umbral | Siguiente paso | Qué lo habilita ya |
|---|---|---|---|
| Latencia sync Sheets | p95 > 5s o cuotas 429 frecuentes | cola batch + backoff + delta sync | adaptador aislado en `sync_gsheet` |
| Conflictos de edición | >5% escrituras semanales | bloqueo optimista/revisión | `sync_version`, auditoría |
| Carga ML/cálculo | >30% CPU sostenido en PC objetivo | extraer núcleo a Rust/PyO3 | puerto en application, infra/native.py |
| Tamaño DB local | >1GB o consultas complejas lentas | evaluar Postgres local | SQLAlchemy + migraciones |

## Para investigar
- Google Sheets API quotas, service account Drive sharing, gspread vs google-api-python-client, SQLite WAL mode, scikit-learn model persistence, HTMX/FastAPI templates.