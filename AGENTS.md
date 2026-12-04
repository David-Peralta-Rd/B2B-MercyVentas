# AGENTS.md — B2B-MercyVentas

## Stack
- Python 3.12+ (verificar parche estable), uv, FastAPI, Pydantic v2, SQLAlchemy 2.x, SQLite (caché local), Alembic.
- Integración: Google Sheets API / gspread (verificar versión estable).
- ML: scikit-learn (modelo sencillo local). Rust reservado para núcleos CPU-bound con ADR.
- Calidad: pytest, ruff, mypy. Docker + docker compose (dev/prod local).

## Comandos
- Instalar: `uv sync`
- Test: `uv run pytest -q`
- Lint y tipos: `uv run ruff check . && uv run mypy src tests tools`
- Arquitectura: `uv run python tools/check_architecture.py`
- Humo de importación: `uv run python tools/smoke_import.py`
- Rutas: `uv run python tools/check_paths.py`
- docs-check: `uv run python tools/docs_check.py --write`
- new-module: `uv run nuevo-modulo <nombre>`
- suite: `uv run python tools/docs_check.py --write && uv run ruff check . && uv run mypy src tests tools && uv run python tools/check_architecture.py && uv run python tools/smoke_import.py && uv run pytest -q`
- Migraciones: `cd src && uv run alembic upgrade head`
- Levantar prod: `cd src && docker compose up --build -d`
- Levantar dev: `cd src && docker compose -f docker-compose.dev.yml up --build`
- Tarea guiada: `/guiada <ID>` (el agente ejecuta, explica y demuestra; el humano decide y confirma)

## Skills
- Skills instalados en `.agents/skills/` (espejo en `.claude/skills/`).
- `find-skills` para descubrir/instalar skills. Detalle: `docs/SKILLS.md`.
- Actualizar: `npx skills update`. No edites a mano `SKILL.md` instalados.

## Estructura
- `src/`: código y configuración de ejecución. Módulos por concepto de negocio; interfaz pública en `public.py`.
- `kernel/`: paths, settings, db, errores, logging, tiempo, ids, paginación. Sin negocio.
- Dependencias entre módulos: acíclicas, declaradas en `ARCHITECTURE.md`, verificadas por linter.
- Documentos de un solo módulo viven junto a su código, nunca en `docs/`.

## Nunca
- Crear a mano lo que un generador produce; importar interno de otro módulo.
- Consultar tablas de otro módulo; lógica de negocio en interface o cli.py.
- Crear `utils/`, `helpers/`, `common/`; componer rutas con strings; leer `os.environ` fuera de `kernel/settings.py`.
- Usar `sys.path`, `PYTHONPATH` o imports relativos que salgan del módulo.
- Poner en `docs/` documentos de un solo módulo; editar a mano bloques autogenerados.
- Usar `CMD` en Dockerfile si el entrypoint puede hacerlo; editar Dockerfile sin revisar su par dev.
- Montar volúmenes de código en producción; pinear versiones a mano; usar pre-releases.
- Añadir dependencias sin que la tarea lo pida; hacer commit o push.
- Editar `tasks.md` o tarjetas; tocar archivos fuera de la tarjeta; modificar pruebas para que pasen.
- Leer/imprimir lockfiles, `.venv`, `dist` o migraciones autogeneradas.
- Escribir `unsafe`, `unwrap`, `expect`, `panic` en rutas públicas sin ADR.
- Ejecutar `docker build`, `docker compose up` ni instalaciones salvo que la tarea lo pida.
- Dejar un proceso en primer plano.
- Dejar archivo fuente principal/módulo nuevo o modificado sin su `.md` de documentación viva; crear `.md` por función o cambio menor.

## Regla de Documentación Viva (Obligatoria)
- **Granularidad:** un `.md` por archivo fuente principal o módulo, no por función/cambio menor. Usa `docs/templates/unidad.md`, junto al código.
- **Contenido (80–120 líneas máx):** propósito; contrato (entradas/salidas/errores); dependencias; invariantes; qué NO hacer al modificar.
- **Para ti:** antes de modificar, lee PRIMERO los `.md` locales antes de escanear el árbol.

## Reparto de trabajo
El humano orquesta: decide, cuestiona y verifica. El agente ejecuta. Ninguna tarea le pide al humano escribir código ni configuración; solo lo que exige su identidad o sus secretos (login, credenciales).
- `[DELEGAR]`: modo delegado.
- `[GUIADA]`: modo guiado, solo en sesión interactiva con `/guiada <ID>`. Si no puedes preguntar, para y repórtalo.

## Cómo trabajas (modo guiado)
Manda `/guiada`. Valen los límites de este archivo, con dos cambios: paras a esperar al humano en cada punto de control, y puedes levantar servicios o instalar lo que la tarjeta pida si él lo aprueba (deja detenido lo que levantes).

## Cómo trabajas (modo delegado)
Trabajas sin supervisión. Decide con tarjeta, README del módulo y este archivo; si algo no está claro, para y repórtalo.
1. Lee SOLO tu tarjeta `docs/tasks/<ID>.md` y docs/secciones citadas.
2. Haz solo la tarea pedida por ID, [DELEGAR] (las [GUIADA] van por el modo guiado), dependencias hechas en `tasks.md`.
3. Toca SOLO archivos listados en tarjeta. Si necesitas otro, para y dilo.
4. Pruebas de aceptación son especificación; si no existen/fallan antes, para y reporta (salvo que tu rol sea escribirlas). No cambies pruebas para que pasen.
5. Escribe plan de máximo 3 líneas y continúa sin esperar respuesta.
6. Implementa respetando límites, nombres explícitos, tipos estrictos; rutas/opciones desde kernel. Corre verificación de tarjeta y comandos. No releas; usa salida corta.
7. Antes de cerrar: verifica estructura, Dockerfiles/compose coherentes, conexiones (humo importación, URLs/puertos desde kernel, healthchecks) en **un solo comando `&&`** con salida corta. Reintenta solo paso fallido (máx 3). Si persiste, PARA y reporta.
8. Por cada archivo fuente principal/módulo nuevo/modificado: crea/actualiza su `.md` (80-120 líneas). Actualiza docs listados por tarjeta y corre `docs-check --write`. Lee `.md` locales antes de escanear.
9. No commit/push, no instalar deps salvo pedido, no editar `tasks.md`/tarjetas.
10. Responde en ≤10 líneas: ID, archivos cambiados, resultado comandos (ok/falla), dudas/decisiones. Sin código ni diff.