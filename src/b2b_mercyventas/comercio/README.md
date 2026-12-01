---
modulo: comercio
tipo: hub
estado: borrador
resumen: Compras, ventas y costos trazables.
---

# comercio

## Qué hace y qué NO hace
- Hace: registrar compras y ventas con líneas, costos/precios históricos, fuente trazable.
- No hace: cálculo agregado de ganancias ni ML.

## API pública
- `health() -> str`

## Reglas e invariantes
- Líneas copian precio/costo al momento de operación. Toda venta/compra tiene fecha, usuario y origen.

## Dependencias permitidas
- `kernel`, `identidad`, `catalogo`, `inventario`

## Eventos
- `comercio.venta_registrada`, `comercio.compra_registrada` (futuro)

## Mapa del módulo
<!-- docs:index:start -->
<!-- docs:index:end -->

## Cómo extenderlo
Agregar casos de uso; exponer por `public.py`.

## Para investigar
- devoluciones, descuentos compuestos.