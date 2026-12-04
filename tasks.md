# tasks — B2B-MercyVentas

Lanzar:
- [DELEGAR]: `claude -p "Haz la tarea Txx de tasks.md"`
- [GUIADA]: en una sesión interactiva, `/guiada Txx` (no usar `claude -p`: necesita tus respuestas).

Etiquetas: **[GUIADA]** = crítica (diseño, seguridad, base de datos); la ejecuta el agente explicando cada paso, yo decido, la veo funcionar y confirmo que la entiendo. **[DELEGAR]** = mecánica; la hace el agente y yo reviso el diff.
Cada tarea: menos de 2 horas, toca un solo módulo y como máximo 3 archivos fuente más sus pruebas y documentos.

| ID | Hito | Tipo | Nivel | Depende | Módulo | Título | Estado |
|----|------|------|-------|---------|--------|--------|--------|
| T01 | 0 | [GUIADA] | 3 | — | kernel | Activar esqueleto andante (health, Docker, smoke, docs-check) | completado |
| T02 | 0 | [GUIADA] | 3 | T01 | kernel | Revisar entrypoints, Dockerfiles, compose, lockfile y amenazas | completado |
| T03 | 1 | [GUIADA] | 3 | T01 | identidad | Modelo de usuarios/roles y autenticación local argon2id | pendiente |
| T04 | 1 | [DELEGAR] | 2 | T03 | catalogo | CRUD categorías y productos con validación | pendiente |
| T05 | 1 | [DELEGAR] | 2 | T04 | inventario | Movimientos de stock y snapshot por producto | pendiente |
| T06 | 1 | [DELEGAR] | 2 | T04,T05 | comercio | Registrar compras y ventas con líneas trazables | pendiente |
| T07 | 1 | [GUIADA] | 3 | T06 | ganancias | Cálculo de ganancia bruta trazable (COGS/fórmula/fuente) | pendiente |
| T08 | 1 | [GUIADA] | 3 | T03,T04 | sync_gsheet | Adaptador Google Sheets: pull/push, validación, cuarentena | pendiente |
| T09 | 1 | [DELEGAR] | 2 | T06,T07 | pronostico | ML sencillo: probabilidad de crecimiento o insuficiente | pendiente |
| T10 | 1 | [GUIADA] | 2 | T07,T08,T09 | kernel | Integración MVP, reportes básicos y verificación final | pendiente |

Convenciones:
- Nivel 1 (mecánica): esquemas, CRUD sobre patrón existente, ajustes de Docker, refactors acotados, documentos de unidad. Modelo económico.
- Nivel 2 (estándar): casos de uso con reglas de negocio, endpoints, vistas. Modelo medio.
- Nivel 3 (crítica): autenticación, pagos, secretos, migraciones destructivas, permisos, unsafe, concurrencia en Rust, primera función nativa. Siempre [GUIADA] en el núcleo.
- Las tarjetas completas viven en `docs/tasks/Txx.md`. Las tareas del hito 1 son las primeras que se detallan; el resto va en el índice con una línea de contrato.
- Ninguna tarea depende de una [GUIADA] que no haya confirmado.
- La verificación del agente es un solo comando no interactivo (código de salida 0 = ok), sin navegador ni red.
