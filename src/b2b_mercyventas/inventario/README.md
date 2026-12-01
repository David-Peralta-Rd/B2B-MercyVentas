---
modulo: inventario
tipo: hub
estado: borrador
resumen: Stock y movimientos auditados.
---

# inventario

## Qué hace y qué NO hace
- Hace: registrar entradas/salidas/ajustes de stock, snapshot por producto.
- No hace: calcular ganancias ni gestionar precios.

## API pública
- `health() -> str`

## Reglas e invariantes
- Todo movimiento tiene motivo, usuario y referencia. No stock negativo sin regla explícita.

## Dependencias permitidas
- `kernel`, `identidad`, `catalogo`

## Eventos
- `inventario.stock_actualizado` (futuro)

## Mapa del módulo
<!-- docs:index:start -->
<!-- docs:index:end -->

## Cómo extenderlo
Casos de uso en application; exponer por `public.py`.

## Para investigar
- ajustes con aprobación admin.