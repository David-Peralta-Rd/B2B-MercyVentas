"""Errores base del sistema."""


class AppError(Exception):
    """Error base de la aplicación."""


class ConfigError(AppError):
    """Configuración inválida o faltante."""


class NotFoundError(AppError):
    """Recurso no encontrado."""


class ValidationError(AppError):
    """Datos inválidos en frontera."""
