# Convenciones de datos — B2B-MercyVentas

## Columnas base (todas las tablas de negocio)
- `id` TEXT (ULID/UUID string) PK.
- `created_at` TEXT (ISO8601 UTC) NOT NULL.
- `updated_at` TEXT (ISO8601 UTC) NOT NULL.
- `deleted_at` TEXT NULL (solo si hay borrado lógico).
- `sync_version` INTEGER NOT NULL DEFAULT 0 (control optimista/sync).
- `source` TEXT NOT NULL DEFAULT 'local' (`local|gsheet|import`).
- `source_ref` TEXT NULL (id/fila/rango en Google Sheets cuando aplique).

## Reglas
- SQLite local para caché/auditoría; tipos exactos SQLite en implementación, semántica documentada aquí.
- Montos monetarios: `INTEGER` centavos o `TEXT` decimal fijo; nunca float. MVP: `amount_cents INTEGER NOT NULL` + `currency TEXT NOT NULL DEFAULT 'USD'`.
- Cantidades: `NUMERIC`/`TEXT` decimal controlado según unidad; MVP stock entero o decimal simple con escala definida por producto.
- Valores históricos se copian en el registro (precio/costo en venta/compra no depende de cambios futuros del catálogo).
- Toda tabla tiene dueño en un módulo; sin FK cross-módulo en DB. Referencias por id.
- Índices solo para consultas reales de v1.
- Máx. 2 columnas reservadas por tabla, nulables, con razón documentada.

## Google Sheets (fuente grupal)
- Cada pestaña tiene fila de encabezado estable; columnas mapeadas por nombre en `sync_gsheet`.
- Filas inválidas no se importan silenciosamente: se registran en cuarentena/auditoría.
- Campos obligatorios por entidad: id, updated_at, updated_by o source_ref según pestaña.