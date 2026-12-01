# Requisitos — B2B-MercyVentas

Proyecto: B2B-MercyVentas
Idea: Aplicación B2B familiar para gestionar catálogo, stock, compras, costos, ventas y ganancias, con lectura de datos desde la nube y operación local en cada computadora. Incluye un modelo sencillo de ML para estimar probabilidad de crecimiento.
Plazo: 15 días (tiempo disponible amplio; no es la restricción principal)
Carga: Debe correr de manera local, optimizado con Docker y consumo máximo controlado para no exceder recursos de PCs familiares. Procesos potencialmente pesados: sincronización/lectura de hoja en nube, consolidación de métricas y entrenamiento/inferencia ML ligera.
Notas: Desarrollo en Python; opciones pesadas o de alto escalado podrán escribirse en Rust (solo con señal/ADR). La fuente de datos grupal en línea es un archivo Excel en Google Sheets (Google Drive), por decisión del cliente. Debe correr de manera local en cada computadora, leyendo datos de la nube.
Referencia: No provista.

## Respuestas de aclaración (2026-12-01)

1. **Base de datos grupal en línea**: Excel subido como Google Sheets en Google Drive. No es la opción más elegante, pero es requisito del cliente.
2. **Usuarios**: ~10 personas. Pocos roles y permisos en general.
3. **MVP**: registrar productos por categoría, con stock, ventas, costos, compras, ganancias; modelo sencillo de machine learning que revise estadísticas y dé una probabilidad de posible crecimiento; todo leyendo datos de la nube y funcionando local en cada máquina.
4. **Ganancias**: debe estar bien construida, con manejo claro de fuente y trazabilidad (costos/compras/ventas origen).

## Supuestos

- **Arquetipo**: Full-stack con interfaz propia, operación local por PC (Docker). No multi-tenant SaaS.
- **Fuente de verdad**: Google Sheets es la fuente grupal en línea. La app local mantiene una caché/snapshot local (SQLite o archivo estructurado) para rendimiento, operación resiliente y cálculo; sincroniza por lectura/escritura controlada con Google Sheets. Conflictos: política last-write-wins con registro de auditoría y marca de tiempo; se detalla en ADR.
- **Acceso a Google Sheets**: vía cuenta de servicio o credenciales OAuth configuradas por entorno (no hardcodeadas). Se define en settings/kernel; "verificar" scopes mínimos de Google Sheets/Drive API.
- **Usuarios/roles**: 10 usuarios aprox., 3 roles MVP: `admin` (gestiona catálogo/usuarios/config), `operador` (registra compras/ventas/stock), `consulta` (solo lectura/reportes). Autenticación local con contraseña hasheada (argon2id); usuarios almacenados en fuente local/sincronizada según ADR.
- **Moneda**: moneda única configurable (default USD), montos como `Decimal`/entero de centavos; sin multi-moneda en MVP.
- **Ganancia**: ganancia bruta = ingresos de venta - costo de bienes vendidos (COGS) trazable por venta/lote; se reporta por producto, categoría y periodo. No incluye impuestos/gastos operativos complejos en MVP.
- **ML MVP**: modelo sencillo (regresión logística o árbol simple/score estadístico) sobre historial de ventas/stock/margen; salida: probabilidad 0-100% de crecimiento por producto/categoría en ventana configurable. Entrena localmente; no requiere GPU; artefacto versionado localmente.
- **Interfaz**: web local accesible en navegador (`localhost`), una instancia por PC.
- **Rust**: sin cuello de botella medido en MVP; se deja puerto/preparación para nativizar consolidaciones/ML batch si se justifica. Núcleo Python primero.