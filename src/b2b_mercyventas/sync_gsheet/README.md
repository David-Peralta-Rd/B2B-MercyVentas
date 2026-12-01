---
modulo: sync_gsheet
tipo: hub
estado: borrador
resumen: Sync auditado con Google Sheets.
---

# sync_gsheet

## Qué hace y qué NO hace
- Hace: pull/push controlado con Google Sheets, validación de esquema, cuarentena, auditoría, conflictos.
- No hace: lógica de negocio de dominio; no expone credenciales.

## API pública
- `health() -> str`

## Reglas e invariantes
- Solo infrastructure conoce gspread/Google API. Validar antes de aplicar. LWW auditado por defecto.

## Dependencias permitidas
- `kernel`, `identidad`, `catalogo`, `inventario`, `comercio`

## Eventos
- `sync.pull_completado`, `sync.conflicto` (futuro)

## Mapa del módulo
<!-- docs:index:start -->
<!-- docs:index:end -->

## Cómo extenderlo
Puerto de sync en application; adaptador gspread en infrastructure.

## Para investigar
- Google Sheets API quotas, backoff, idempotencia.