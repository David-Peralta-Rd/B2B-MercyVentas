# ADR 0003: Google Sheets como fuente grupal en línea

- Fecha: 2026-12-01
- Estado: aceptada

## Contexto
El cliente exige que la base de datos grupal en línea sea un Excel en Google Sheets (Google Drive). La app debe correr local en cada PC con consumo controlado. Se requiere claridad en ganancias y trazabilidad.

## Opciones
1. **Google Sheets como fuente grupal + caché SQLite local + sync auditado** — A favor: cumple requisito cliente, resiliencia local, consultas rápidas. En contra: complejidad de mapeo/sync. Costo: medio.
2. **Google Sheets directo sin caché** — A favor: sin duplicidad. En contra: latencia/cuota, sin offline, difícil integridad. Costo: bajo inicial.
3. **Migrar a DB cloud** — A favor: robustez. En contra: contradice requisito explícito del cliente. Costo: político/funcional inaceptable ahora.

## Decisión
Adoptar **Opción 1**. Se define una plantilla de hoja con pestañas/columnas versionadas (contrato de datos). La app valida esquema al leer; cambios de esquema requieren migración de mapeo versionada.

## Alternativas descartadas
- Opción 2 por fragilidad operativa.
- Opción 3 por requisito del cliente; se reconsidera solo si cliente lo aprueba.

## Consecuencias
- Más fácil: cumplir requisito y operar local.
- Más difícil: gobernanza de la hoja (ediciones manuales, tipos). Se mitiga con validación, cuarentena y auditoría.

## Cuándo reconsiderarla
- Si Google API/cuotas o edición manual rompen integridad frecuentemente; proponer migración con datos exportables.