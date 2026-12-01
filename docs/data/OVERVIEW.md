# Vista general de datos — B2B-MercyVentas

Fuente grupal en línea: Google Sheets (Google Drive). Caché operativa local: SQLite por PC.

```mermaid
erDiagram
  CATEGORIA ||--o{ PRODUCTO : contiene
  PRODUCTO ||--o{ MOVIMIENTO_STOCK : tiene
  PRODUCTO ||--o{ LINEA_COMPRA : referencia
  PRODUCTO ||--o{ LINEA_VENTA : referencia
  COMPRA ||--o{ LINEA_COMPRA : contiene
  VENTA ||--o{ LINEA_VENTA : contiene
  VENTA ||--o{ CALCULO_GANANCIA : genera
  LINEA_VENTA ||--|| CALCULO_GANANCIA : traza
  PRODUCTO ||--o{ PRONOSTICO_CRECIMIENTO : evalua
  USUARIO ||--o{ AUDIT_SYNC : ejecuta
```

## Módulos y datos
| Módulo | Entidades dueño | Notas |
|---|---|---|
| identidad | usuarios, roles_usuario, sesiones/audit_auth | credenciales locales hasheadas |
| catalogo | categorias, productos | producto referencia categoria por id |
| inventario | movimientos_stock, snapshot_stock | entradas/salidas/ajustes auditados |
| comercio | compras, lineas_compra, ventas, lineas_venta | copia precio/costo histórico |
| ganancias | calculos_ganancia, reportes_cache? | trazabilidad a venta/linea/costo |
| pronostico | modelos_ml, predicciones_crecimiento | artefactos locales versionados |
| sync_gsheet | sync_state, sync_conflicts, sync_quarantine | mapeo y auditoría de sync |