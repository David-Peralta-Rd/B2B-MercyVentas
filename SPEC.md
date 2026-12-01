# SPEC — B2B-MercyVentas

## Problema
Una familia gestiona un negocio B2B con información dispersa (catálogo, stock, compras, ventas, costos y ganancias). Hoy no hay una herramienta local unificada que permita operar en cada PC, usar una fuente grupal en la nube (Google Sheets en Google Drive, requisito del cliente) y obtener indicadores claros de ganancia y probabilidad de crecimiento.

## Usuarios
- **Admin familiar**: configura catálogo, usuarios, roles y parámetros; revisa ganancias y pronósticos.
- **Operador**: registra productos, compras, ventas, costos y movimientos de stock.
- **Consulta**: visualiza catálogo, stock, reportes de ganancias y pronósticos; sin modificar datos operativos.

~10 usuarios totales, pocos roles/permisos.

## Alcance (MVP)
- **Catálogo**: alta/edición/baja lógica de productos por categoría; SKU/nombre, categoría, costo base, precio referencia, estado.
- **Stock**: registro de existencias y movimientos (entrada por compra, salida por venta, ajuste manual auditado).
- **Compras/costos**: registro de compras con proveedor opcional, fecha, líneas, cantidad, costo unitario; fuente trazable.
- **Ventas**: registro de ventas con fecha, líneas, cantidad, precio unitario, descuento simple; fuente trazable.
- **Ganancias**: cálculo de ganancia bruta por venta, producto, categoría y periodo; COGS trazable al origen (compra/costo). Reporte claro con filtros por periodo/categoría/producto.
- **ML crecimiento**: modelo sencillo local que revisa estadísticas históricas y entrega probabilidad (0-100%) de posible crecimiento por producto/categoría en ventana configurable; muestra features/base usada.
- **Sincronización Google Sheets**: lectura de datos desde Google Sheets (fuente grupal en línea) y escritura controlada de cambios; caché local para operación rápida.
- **Identidad y permisos**: login local, ~10 usuarios, roles `admin|operador|consulta`, autorización deny-by-default.
- **Operación local**: ejecución por Docker en cada PC; consumo de recursos acotado; configuración por entorno.

## Fuera de alcance
- Multi-moneda, impuestos complejos, contabilidad completa, nómina.
- Edición colaborativa en tiempo real tipo Google Docs dentro de la app.
- App móvil nativa, multi-sucursal avanzada, integraciones de pago/banca.
- ML avanzado/GPU/AutoML; solo modelo sencillo interpretable en MVP.
- Reemplazar Google Sheets como fuente grupal (es requisito del cliente).

## Criterios de aceptación (medibles)
- [ ] Un admin puede crear categoría y producto, y un operador registrar compra y venta; el stock y la ganancia bruta se actualizan coherentemente en menos de 2 s p95 en operación local con caché.
- [ ] Toda ganancia mostrada incluye trazabilidad: venta origen, costo/compra origen, cantidad, precio, costo unitario y fórmula aplicada.
- [ ] La app lee datos desde un Google Sheet configurado y refleja cambios en la caché local; ante fallo de red, opera en modo lectura con último snapshot e indica estado de sincronización.
- [ ] El modelo ML genera probabilidad de crecimiento (0-100%) por producto/categoría con historial mínimo configurable; si no hay datos suficientes, devuelve estado "insuficiente" y no un número engañoso.
- [ ] Existen 3 roles con permisos enforced: consulta no puede crear/modificar; operador no puede gestionar usuarios; admin tiene control total.
- [ ] `docker compose up --build` levanta la app local; healthcheck responde OK; no se requieren secretos hardcodeados.
- [ ] Pruebas automatizadas cubren: cálculo de ganancia, autorización por rol, parsing/sync de hoja (mock), y contrato del predictor ML.

## Riesgos y supuestos
- **Google Sheets como DB**: límites de cuota, latencia, concurrencia y tipos débiles. Mitigación: caché local, operaciones por lote, reintentos con backoff, validación estricta de esquema, auditoría de sync.
- **Conflictos multi-PC**: dos PCs editan antes de sync. Mitigación: last-write-wins con `updated_at`, `updated_by`, log de conflictos; ADR define política.
- **Calidad de datos en hoja**: filas manuales inválidas. Mitigación: capa de validación, cuarentena de filas inválidas, reporte de errores.
- **ML con pocos datos**: predicción poco fiable. Mitigación: umbral mínimo de datos, salida "insuficiente", explicabilidad básica.
- **Secretos/credenciales Google**: riesgo de fuga. Mitigación: env/secret files, nunca en repo, principio de mínimo privilegio.

## Decisiones abiertas
- **Credencial Google (service account vs OAuth usuario)** — decide: cliente/admin, antes de: T03. Impacta onboarding y permisos de Drive.
- **Estructura exacta de la hoja Google Sheets (pestañas/columnas)** — decide: cliente + equipo, antes de: T03. Se entrega plantilla inicial en ADR/docs.
- **Política fina de conflicto de sync (LWW vs bloqueo por fila)** — decide: equipo, antes de: T03. Default propuesto: LWW auditado.