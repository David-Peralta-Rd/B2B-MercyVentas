---
modulo: comercio
tipo: stack
estado: borrador
resumen: Operaciones de compra/venta.
---

# Stack — comercio

## Tecnologías
| Tecnología | Para qué se usa aquí | Por qué esta y no otra | Alternativa descartada | Reconsiderar cuando |
|---|---|---|---|---|
| SQLAlchemy/SQLite | compras/ventas | local, transaccional | Postgres | concurrencia alta |

## Procesos con potencial de peso
| Proceso | Carga hoy | Señal que dispara el cambio | Estado | Puerto | Benchmark base |
|---|---|---|---|---|---|
| reporte ventas masivo | baja | >100k líneas | Python | n/a | pendiente |

## Para investigar
- idempotencia en sync.