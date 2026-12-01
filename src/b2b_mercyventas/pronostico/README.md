---
modulo: pronostico
tipo: hub
estado: borrador
resumen: Probabilidad de crecimiento con ML sencillo.
---

# pronostico

## Qué hace y qué NO hace
- Hace: entrenar/inferir modelo sencillo local; devolver probabilidad 0-100% o "insuficiente".
- No hace: decisiones automáticas de negocio; no usa GPU.

## API pública
- `health() -> str`

## Reglas e invariantes
- Si historial < umbral configurable, respuesta `insuficiente`. Incluir features/base usada.

## Dependencias permitidas
- `kernel`, `identidad`, `catalogo`, `comercio`, `ganancias`

## Eventos
- `pronostico.generado` (futuro)

## Mapa del módulo
<!-- docs:index:start -->
<!-- docs:index:end -->

## Cómo extenderlo
Puerto de modelo en application; implementación sklearn en infrastructure.

## Para investigar
- scikit-learn LogisticRegression/DecisionTree, calibración, persistencia joblib.