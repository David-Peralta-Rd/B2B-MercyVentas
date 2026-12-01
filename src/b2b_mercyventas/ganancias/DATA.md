---
modulo: ganancias
tipo: datos
estado: borrador
resumen: Resultados de ganancia trazables.
---

# Datos — ganancias

## Tablas
### calculos_ganancia
Propósito: resultado trazable por línea de venta.

| Columna | Tipo | Parámetros |
|---|---|---|
| id | TEXT | PK |
| venta_id | TEXT | NOT NULL ref por id |
| linea_venta_id | TEXT | NOT NULL ref por id |
| producto_id | TEXT | NOT NULL ref por id |
| ingreso_cents | INTEGER | NOT NULL |
| costo_cents | INTEGER | NOT NULL |
| ganancia_cents | INTEGER | NOT NULL |
| formula | TEXT | NOT NULL |
| fuente_costo | TEXT | NOT NULL |

## Para investigar
- cache de reportes por periodo.