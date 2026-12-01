# Modelo de amenazas — B2B-MercyVentas

Ligero (STRIDE). Objetivo: OWASP ASVS nivel 1; subir a nivel 2 en auth/sesiones y manejo de credenciales Google.

## Activos
- Credenciales de usuarios locales y sesiones.
- Credenciales/config de Google Sheets API (service account/OAuth).
- Datos de negocio: catálogo, costos, compras, ventas, ganancias.
- Artefactos ML y reportes de ganancia.
- Caché SQLite local y logs de auditoría.

## Amenazas y mitigaciones
| Amenaza | Riesgo | Mitigación |
|---|---|---|
| Spoofing | acceso no autorizado | login local, argon2id, sesión segura, rate limit login |
| Tampering | alteración de stock/ganancias/sync | validación en frontera, transacciones SQLite, auditoría, sync_version |
| Repudiation | usuario niega operación | audit log con user_id, timestamp, acción, before/after resumido |
| Information disclosure | fuga de credenciales/datos | secretos por env/archivo fuera repo, .dockerignore, logs sin secretos, mínimo privilegio Google |
| DoS | consumo excesivo local o cuota Sheets | límites de payload, paginación, backoff/retry, timeouts, caché local |
| Elevation of privilege | consulta hace acción admin | autorización deny-by-default por rol, checks a nivel de objeto/caso de uso |

## Riesgos aceptados (MVP)
- Google Sheets editable manualmente por usuarios con acceso Drive: se mitiga con validación/cuarentena, no se elimina.
- Conflictos LWW pueden sobrescribir edición concurrente: auditado; revisar si frecuencia crece.
- Sin MFA en MVP local familiar; reconsiderar si crece exposición.

## Controles operativos
- Contenedores no root, imagen mínima, sin secretos en imagen.
- Dependencias con lockfile y auditoría en CI (verificar herramienta).
- Backups/export de SQLite y plantilla de Sheets documentados.