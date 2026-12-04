# Changelog — B2B-MercyVentas

## [Unreleased]
### Changed
- Flujo de trabajo: las tareas `[YO]` pasan a `[GUIADA]`, con el comando `/guiada <ID>`.

### Added
- Bootstrap de arquitectura: `REQUIREMENTS.md`, `SPEC.md`, ADRs 0001-0003, arquitectura, datos, seguridad, roadmap y tareas.
- Esqueleto andante: FastAPI `/health` y `/ready`, kernel base, módulos iniciales, Docker dev/prod, herramientas de verificación.
- Generador `nuevo-modulo` y plantillas de módulo Python.
- Primer test de aceptación `tests/test_health.py`.