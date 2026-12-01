# ADR 0002: Arquitectura modular y estrategia de sincronización

- Fecha: 2026-12-01
- Estado: aceptada

## Contexto
El sistema corre local en cada PC, usa Google Sheets como fuente grupal en línea, y debe soportar catálogo, inventario, compras/ventas, ganancias trazables y ML de crecimiento. Se requiere bajo acoplamiento, testabilidad y operación con conectividad intermitente.

## Opciones
1. **Monolito modular con caché local SQLite + adaptador Google Sheets + sync explícito** — A favor: simple de operar, límites claros, testable con mocks, funciona offline en lectura. En contra: complejidad de sync/conflictos. Costo: medio.
2. **Microservicios local** — A favor: aislamiento. En contra: sobredimensionado, más consumo/operación. Costo: alto.
3. **App directa sobre Google Sheets sin dominio local** — A favor: simple inicial. En contra: frágil, lento, difícil de testear, mala trazabilidad. Costo: bajo inicial, alto a mediano plazo.

## Decisión
Adoptar **monolito modular** en `src/`. Módulos por concepto de negocio, interfaz `public.py`, capas interface→application→domain, infrastructure implementa puertos. `kernel/` transversal.

### Módulos MVP
- `kernel`: settings, paths, logging, errores, tiempo, ids, paginación, db local.
- `identidad`: usuarios, roles, auth, autorización.
- `catalogo`: categorías y productos.
- `inventario`: stock y movimientos.
- `comercio`: compras, ventas, costos; fuente trazable.
- `ganancias`: cálculo y reportes de ganancia/COGS.
- `pronostico`: ML crecimiento.
- `sync_gsheet`: adaptador Google Sheets, mapeo hoja<->dominio, sync, conflictos, auditoría.

### Sync
- Google Sheets = fuente grupal en línea; SQLite local = caché operativa y soporte offline de lectura.
- Sync pull al iniciar y bajo demanda; push de cambios locales en cola con reintento.
- Política inicial: **last-write-wins auditado** con `updated_at`, `updated_by`, `sync_version`; conflictos registrados en log/auditoría.
- Validación estricta de filas; filas inválidas a cuarentena, no bloquean el resto.

### Frontera
- Solo `sync_gsheet/infrastructure` conoce gspread/Google API.
- Dominio no depende de formato de hoja.
- ML en `pronostico` consume datos vía puertos/repos locales, no API externa directa.

## Alternativas descartadas
- Microservicios: innecesarios para 10 usuarios locales.
- Escritura directa sin cola/auditoría: riesgo de pérdida y conflictos silenciosos.

## Consecuencias
- Más fácil: testear dominio, cambiar estrategia de sync, operar offline lectura.
- Más difícil: mantener mapeo hoja-dominio y resolver conflictos.

## Cuándo reconsiderarla
- Si se abandona Google Sheets por DB central: reemplazar adaptador `sync_gsheet`, mantener puertos de dominio.
- Si conflictos frecuentes > 5% de escrituras semanales: evaluar bloqueo optimista por fila o flujo de revisión.