# ADR 0001: Stack tecnológico base

- Fecha: 2026-12-01
- Estado: aceptada

## Contexto
B2B-MercyVentas es una app familiar B2B que corre localmente en ~10 PCs (Docker), consume recursos acotados, usa Google Sheets (Google Drive) como fuente grupal en línea por requisito del cliente, y requiere ganancias trazables y un modelo ML sencillo de probabilidad de crecimiento. Plazo 15 días, MVP.

## Opciones
1. **Python + FastAPI + SQLite local + integración Google Sheets API + scikit-learn ligero** — A favor: rápido para MVP, buen ecosistema datos/ML, tipado con Pydantic/mypy, simple de operar en Docker local. En contra: dos fuentes de datos (Sheets + caché local) añaden complejidad de sync; Python más lento en CPU-bound. Costo: bajo-medio.
2. **Django + Postgres local + Celery** — A favor: batteries included, admin, ORM maduro. En contra: más pesado para consumo local acotado, más piezas operativas (Redis/Celery/Postgres) para 10 usuarios locales. Costo: medio-alto.
3. **Node/TS full-stack** — A favor: un lenguaje en front/back. En contra: ML/analítica menos ergonómico que Python; no aprovecha fortaleza del equipo/contexto Python indicado por cliente. Costo: medio.

## Decisión
Elegir **Opción 1**: Python 3.12+ (verificar parche estable), FastAPI, Pydantic v2, SQLAlchemy 2.x + SQLite para caché local, Alembic para migraciones locales, `gspread`/Google API Client (verificar) para Google Sheets, `scikit-learn` para ML sencillo, `pandas` opcional solo si justifica (preferir stdlib/csv/estructuras simples por consumo), Jinja2+HTMX o frontend ligero servido por FastAPI para MVP (interfaz web local). Docker + docker compose para dev/prod local. uv para gestión de dependencias y lockfile.

Rust se reserva para núcleos CPU-bound con señal medida (consolidación masiva/ML batch) vía PyO3/maturin; no en MVP salvo ADR específico.

## Alternativas descartadas
- **Postgres local por PC**: sobrecosto operativo para una app familiar local con caché; SQLite basta para snapshot/caché y auditoría local. Reconsiderar si hay concurrencia multi-proceso local real o volumen alto.
- **Usar Google Sheets como única "BD" sin caché**: latencia, cuota, fragilidad ante red y dificultad para consultas/reportes. Inaceptable para experiencia local.
- **Django/Celery**: demasiada infraestructura para MVP y restricción de consumo.

## Consecuencias
- Más fácil: entregar MVP rápido, ML en Python, operación local simple, Docker liviano.
- Más difícil: diseñar sync bidireccional Sheets<->caché, manejar conflictos y validación de esquema de hoja; disciplina para no acoplar lógica a gspread.

## Cuándo reconsiderarla
- Si usuarios concurrentes locales > 1 proceso con escrituras intensas o DB local > 1GB con consultas complejas: evaluar Postgres local.
- Si sync con Sheets supera cuotas/latencia aceptable (p95 > 5s en lecturas normales) o requiere colaboración fuerte: evaluar backend cloud con DB gestionada.
- Si ML/procesamiento consume > 30% CPU sostenido en PC objetivo: evaluar extracción a Rust (ADR).