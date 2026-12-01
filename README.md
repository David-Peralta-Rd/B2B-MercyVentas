# B2B-MercyVentas

Aplicación B2B familiar para catálogo, stock, compras/ventas, ganancias trazables y pronóstico ML, operando local en Docker con Google Sheets como fuente grupal en línea.

## Novedades
- v0.1.0 — bootstrap: SPEC/ADRs/arquitectura, esqueleto FastAPI, módulos base, herramientas y primer test de aceptación.

## Cómo correrlo
```bash
cp src/.env.example src/.env
cd src && docker compose up --build
```

Dev: `cd src && docker compose -f docker-compose.dev.yml up --build`

## Skills
- Skills instalados en `.agents/skills/` (espejo en `.opencode/skills/`).
- `project-architect` lee `REQUIREMENTS.md` y genera el diseño con `/bootstrap`.
- `find-skills` para descubrir más skills.

## Mapa de documentación

<!-- docs:index:start -->
## Raíz
- `AGENTS.md`
- `CHANGELOG.md`
- `CLAUDE.md`
- `README.md`
- `REQUIREMENTS.md`
- `SECURITY.md`
- `SPEC.md`
- `tasks.md`

## docs/
- `docs/AGENT_WORKFLOW.md`
- `docs/ARCHITECTURE.md`
- `docs/ROADMAP.md`
- `docs/SKILLS.md`
- `docs/adr/0001-stack.md`
- `docs/adr/0001-template.md`
- `docs/adr/0002-arquitectura.md`
- `docs/adr/0003-google-sheets-fuente-grupal.md`
- `docs/data/CONVENTIONS.md`
- `docs/data/OVERVIEW.md`
- `docs/security/DEPENDENCIES.md`
- `docs/security/THREAT_MODEL.md`
- `docs/tasks/T01.md`
- `docs/tasks/T02.md`
- `docs/tasks/T03.md`
- `docs/templates/ESCALAR.md`
- `docs/templates/module/DATA.md`
- `docs/templates/module/README.md`
- `docs/templates/module/STACK.md`
- `docs/templates/module/python/DATA.md`
- `docs/templates/module/python/README.md`
- `docs/templates/module/python/STACK.md`
- `docs/templates/module/rust/README.md`
- `docs/templates/task.md`
- `docs/templates/unidad.md`
<!-- docs:index:end -->
