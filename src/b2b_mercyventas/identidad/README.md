---
modulo: identidad
tipo: hub
estado: borrador
resumen: Usuarios, roles y autorización local.
---

# identidad

## Qué hace y qué NO hace
- Hace: gestionar usuarios locales, roles (`admin|operador|consulta`), autenticación y checks de autorización.
- No hace: lógica de negocio de catálogo/comercio; no almacena secretos en código.

## API pública
- `UserRef`: referencia inmutable de usuario.
- `health() -> str`: humo del módulo.

## Reglas e invariantes
- Deny-by-default. Contraseñas con argon2id (verificar lib). Sesiones/tokens según ADR.

## Dependencias permitidas
- `kernel`

## Eventos
- `identidad.usuario_creado` (futuro)

## Mapa del módulo
<!-- docs:index:start -->
<!-- docs:index:end -->

## Cómo extenderlo
Agregar caso de uso en application, exponer por `public.py`, tests por capa.

## Para investigar
- argon2id, FastAPI security, RBAC simple.