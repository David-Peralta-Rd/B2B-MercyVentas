# Roadmap — B2B-MercyVentas

## Ahora (v1 / MVP 15 días)
- Esqueleto andante: Docker, kernel, health, CI local, docs-check.
- Identidad: usuarios, roles admin/operador/consulta, auth local.
- Catálogo: categorías, productos.
- Inventario: stock y movimientos.
- Comercio: compras, ventas, costos trazables.
- Ganancias: cálculo bruto trazable por venta/producto/categoría/periodo.
- Sync Google Sheets: pull/push controlado, validación, cuarentena, auditoría.
- Pronóstico ML: probabilidad de crecimiento con umbral de datos insuficientes.

## Siguiente
- Reportes exportables (CSV/PDF), dashboard KPI.
- Política de conflictos avanzada y resolución manual.
- Backups automatizados y restauración verificada.
- Observabilidad más rica (métricas p95, alertas locales).

## Después
- Migración opcional de Google Sheets a DB central si cliente lo aprueba.
- Multi-moneda/impuestos/gastos operativos.
- ML más robusto con backtesting y explicabilidad ampliada.

## Ideas y futuros desarrollos
- **Rust para consolidaciones/ML batch**: por qué no ahora: sin señal medida en MVP; qué lo habilita: puertos en application, `infrastructure/native.py`, ADR y benchmark base.
- **Modo offline con sync diferido completo**: por qué no ahora: complejidad de conflictos; qué lo habilita: cola de sync, `sync_version`, auditoría.