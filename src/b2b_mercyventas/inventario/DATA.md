---
modulo: inventario
tipo: datos
estado: borrador
resumen: Tablas de stock.
---

# Datos — inventario

## Tablas
### movimientos_stock
Propósito: auditoría de entradas/salidas/ajustes.

| Columna | Tipo | Parámetros |
|---|---|---|
| id | TEXT | PK |
| producto_id | TEXT | NOT NULL ref por id |
| tipo | TEXT | NOT NULL entrada/salida/ajuste |
| cantidad | INTEGER | NOT NULL |
| motivo | TEXT | NOT NULL |
| ref_tipo | TEXT | NULL compra/venta/ajuste |
| ref_id | TEXT | NULL |

## Para investigar
- snapshot_stock materializado.