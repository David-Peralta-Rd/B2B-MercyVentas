---
modulo: pronostico
tipo: stack
estado: borrador
resumen: ML local sencillo.
---

# Stack — pronostico

## Tecnologías
| Tecnología | Para qué se usa aquí | Por qué esta y no otra | Alternativa descartada | Reconsiderar cuando |
|---|---|---|---|---|
| scikit-learn (verificar) | modelo sencillo | maduro, local | deep learning | nunca en MVP |
| joblib | persistencia modelo | simple | pickle crudo | no aplica |

## Procesos con potencial de peso
| Proceso | Carga hoy | Señal que dispara el cambio | Estado | Puerto | Benchmark base |
|---|---|---|---|---|---|
| entrenamiento batch | baja | >50k filas o >30s | Python | nativo candidato | pendiente |

## Para investigar
- feature engineering mínimo, fuga de datos.