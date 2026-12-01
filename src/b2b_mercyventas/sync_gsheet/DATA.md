---
modulo: sync_gsheet
tipo: datos
estado: borrador
resumen: Estado y auditoría de sincronización.
---

# Datos — sync_gsheet

## Tablas
### sync_state
Propósito: cursor/estado por pestaña/entidad.

| Columna | Tipo | Parámetros |
|---|---|---|
| id | TEXT | PK |
| entidad | TEXT | NOT NULL |
| last_pull_at | TEXT | NULL |
| last_push_at | TEXT | NULL |
| cursor | TEXT | NULL |

### sync_conflicts / sync_quarantine
Propósito: conflictos LWW y filas inválidas.

| Columna | Tipo | Parámetros |
|---|---|---|
| id | TEXT | PK |
| entidad | TEXT | NOT NULL |
| detalle_json | TEXT | NOT NULL |
| estado | TEXT | NOT NULL |

## Para investigar
- estrategia de reintento.