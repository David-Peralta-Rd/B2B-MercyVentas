---
modulo: identidad
tipo: datos
estado: borrador
resumen: Usuarios y roles locales.
---

# Datos — identidad

## Tablas
### usuarios
Propósito: cuentas locales de familia.

| Columna | Tipo | Parámetros |
|---|---|---|
| id | TEXT | PK |
| username | TEXT | NOT NULL UNIQUE |
| password_hash | TEXT | NOT NULL |
| role | TEXT | NOT NULL CHECK admin/operador/consulta |
| is_active | INTEGER | NOT NULL DEFAULT 1 |
| created_at | TEXT | NOT NULL |
| updated_at | TEXT | NOT NULL |

## Para investigar
- sesiones, audit_auth.