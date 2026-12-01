---
modulo: inventario
tipo: stack
estado: borrador
resumen: Movimientos de stock.
---

# Stack — inventario

## Tecnologías
| Tecnología | Para qué se usa aquí | Por qué esta y no otra | Alternativa descartada | Reconsiderar cuando |
|---|---|---|---|---|
| SQLite/SQLAlchemy | movimientos y snapshot | local simple | Postgres | concurrencia alta |

## Procesos con potencial de peso
| Proceso | Carga hoy | Señal que dispara el cambio | Estado | Puerto | Benchmark base |
|---|---|---|---|---|---|
| recálculo snapshot | baja | >100k movimientos | Python | n/a | pendiente |

## Para investigar
- snapshot incremental.