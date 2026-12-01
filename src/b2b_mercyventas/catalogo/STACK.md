---
modulo: catalogo
tipo: stack
estado: borrador
resumen: Catálogo de productos.
---

# Stack — catalogo

## Tecnologías
| Tecnología | Para qué se usa aquí | Por qué esta y no otra | Alternativa descartada | Reconsiderar cuando |
|---|---|---|---|---|
| SQLAlchemy/SQLite | persistencia local | simple local | Postgres local | volumen/concurrencia |

## Procesos con potencial de peso
| Proceso | Carga hoy | Señal que dispara el cambio | Estado | Puerto | Benchmark base |
|---|---|---|---|---|---|
| import masivo catálogo | baja | >10k productos | Python | n/a | pendiente |

## Para investigar
- índices por SKU/categoría.