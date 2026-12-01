---
modulo: ganancias
tipo: hub
estado: borrador
resumen: Ganancia bruta trazable.
---

# ganancias

## Qué hace y qué NO hace
- Hace: calcular ganancia bruta por venta/línea/producto/categoría/periodo; exponer trazabilidad COGS.
- No hace: registrar ventas/compras; impuestos contables completos.

## API pública
- `health() -> str`

## Reglas e invariantes
- Toda ganancia muestra fórmula, venta origen, costo origen, cantidad, precio y costo unitario. Montos en centavos.

## Dependencias permitidas
- `kernel`, `identidad`, `catalogo`, `comercio`

## Eventos
- `ganancias.calculada` (futuro)

## Mapa del módulo
<!-- docs:index:start -->
<!-- docs:index:end -->

## Cómo extenderlo
Agregar reportes vía application/public; no duplicar lógica en interface.

## Para investigar
- COGS FIFO/promedio (MVP: costo de línea/compra asociada o costo base definido).