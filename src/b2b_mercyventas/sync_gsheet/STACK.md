---
modulo: sync_gsheet
tipo: stack
estado: borrador
resumen: Adaptador Google Sheets.
---

# Stack — sync_gsheet

## Tecnologías
| Tecnología | Para qué se usa aquí | Por qué esta y no otra | Alternativa descartada | Reconsiderar cuando |
|---|---|---|---|---|
| gspread / google-api-python-client (verificar) | leer/escribir Sheets | requisito cliente | DB cloud | cliente apruebe migración |

## Procesos con potencial de peso
| Proceso | Carga hoy | Señal que dispara el cambio | Estado | Puerto | Benchmark base |
|---|---|---|---|---|---|
| sync completo | media | >5s p95 o cuotas | Python | n/a | pendiente |

## Para investigar
- service account, OAuth, rate limits.