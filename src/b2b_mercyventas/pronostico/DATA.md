---
modulo: pronostico
tipo: datos
estado: borrador
resumen: Predicciones y artefactos ML.
---

# Datos — pronostico

## Tablas
### predicciones_crecimiento
Propósito: resultado de predicción por producto/categoría.

| Columna | Tipo | Parámetros |
|---|---|---|
| id | TEXT | PK |
| sujeto_tipo | TEXT | NOT NULL producto/categoria |
| sujeto_id | TEXT | NOT NULL |
| ventana | TEXT | NOT NULL |
| probabilidad | REAL | NULL si insuficiente |
| estado | TEXT | NOT NULL ok/insuficiente |
| features_json | TEXT | NOT NULL |
| modelo_version | TEXT | NOT NULL |

## Para investigar
- versionado de artefactos.