"""Excepciones específicas para usuarios."""

from .base_exceptions import DomainException


class UserNotFoundError(DomainException):
    """Excepción lanzada cuando un usuario no se encuentra."""
    
    def __init__(self, user_id: str):
        message = f"Usuario con ID {user_id} no encontrado"
        super().__init__(message, "USER_NOT_FOUND")


class UserAlreadyExistsError(DomainException):
    """Excepción lanzada cuando un usuario ya existe."""
    
    def __init__(self, email: str):
        message = f"Usuario con email {email} ya existe"
        super().__init__(message, "USER_ALREADY_EXISTS")


class InvalidEmailError(DomainException):
    """Excepción lanzada cuando el email no es válido."""
    
    def __init__(self, email: str):
        message = f"Email {email} no es válido"
        super().__init__(message, "INVALID_EMAIL")
