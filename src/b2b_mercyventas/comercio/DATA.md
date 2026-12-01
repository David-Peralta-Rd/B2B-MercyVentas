---
modulo: comercio
tipo: datos
estado: borrador
resumen: Compras y ventas.
---

# Datos — comercio

## Tablas
### compras / lineas_compra
Propósito: compras con costo trazable.

| Columna | Tipo | Parámetros |
|---|---|---|
| compra.id | TEXT | PK |
| compra.fecha | TEXT | NOT NULL |
| linea.producto_id | TEXT | NOT NULL |
| linea.cantidad | INTEGER | NOT NULL |
| linea.costo_unit_cents | INTEGER | NOT NULL |

### ventas / lineas_venta
Propósito: ventas con precio trazable.

| Columna | Tipo | Parámetros |
|---|---|---|
| venta.id | TEXT | PK |
| venta.fecha | TEXT | NOT NULL |
| linea.producto_id | TEXT | NOT NULL |
| linea.cantidad | INTEGER | NOT NULL |
| linea.precio_unit_cents | INTEGER | NOT NULL |
| linea.descuento_cents | INTEGER | NOT NULL DEFAULT 0 |

## Para investigar
- proveedor, cliente opcional.