---
modulo: catalogo
tipo: datos
estado: borrador
resumen: Tablas de categorías y productos.
---

# Datos — catalogo

## Tablas
### categorias
Propósito: agrupar productos.

| Columna | Tipo | Parámetros |
|---|---|---|
| id | TEXT | PK |
| nombre | TEXT | NOT NULL UNIQUE |
| estado | TEXT | NOT NULL DEFAULT 'activo' |

### productos
Propósito: items vendibles/comprables.

| Columna | Tipo | Parámetros |
|---|---|---|
| id | TEXT | PK |
| categoria_id | TEXT | NOT NULL ref por id |
| sku | TEXT | NOT NULL UNIQUE |
| nombre | TEXT | NOT NULL |
| costo_base_cents | INTEGER | NOT NULL |
| precio_ref_cents | INTEGER | NOT NULL |
| moneda | TEXT | NOT NULL DEFAULT 'USD' |
| estado | TEXT | NOT NULL DEFAULT 'activo' |

## Para investigar
- historial de precios.