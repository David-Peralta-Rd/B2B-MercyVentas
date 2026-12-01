---
modulo: catalogo
tipo: hub
estado: borrador
resumen: Categorías y productos.
---

# catalogo

## Qué hace y qué NO hace
- Hace: CRUD lógico de categorías y productos; SKU, nombre, categoría, costo base, precio referencia, estado.
- No hace: stock, ventas, compras, ganancias.

## API pública
- `health() -> str`

## Reglas e invariantes
- Producto pertenece a categoría por id. Borrado lógico.

## Dependencias permitidas
- `kernel`, `identidad`

## Eventos
- `catalogo.producto_actualizado` (futuro)

## Mapa del módulo
<!-- docs:index:start -->
<!-- docs:index:end -->

## Cómo extenderlo
Agregar casos de uso y exponer por `public.py`.

## Para investigar
- SKU único, categorías jerárquicas (fuera MVP).