---
modulo: identidad
tipo: stack
estado: borrador
resumen: Auth local y RBAC simple.
---

# Stack — identidad

## Tecnologías
| Tecnología | Para qué se usa aquí | Por qué esta y no otra | Alternativa descartada | Reconsiderar cuando |
|---|---|---|---|---|
| argon2-cffi/passlib (verificar) | hash de contraseñas | estándar fuerte | bcrypt | si restricción de deps |
| Pydantic | validación credenciales | tipado y validación | validación manual | no aplica |

## Procesos con potencial de peso
| Proceso | Carga hoy | Señal que dispara el cambio | Estado | Puerto | Benchmark base |
|---|---|---|---|---|---|
| hash/verificación password | baja | p95 > 200ms | Python | n/a | pendiente |

## Para investigar
- OWASP ASVS auth, argon2id params.