"""Excepciones base del dominio."""


class DomainException(Exception):
    """Excepción base para todas las excepciones del dominio."""
    
    def __init__(self, message: str, error_code: str = None):
        self.message = message
        self.error_code = error_code
        super().__init__(self.message)


class EntityNotFoundError(DomainException):
    """Excepción lanzada cuando una entidad no se encuentra."""
    
    def __init__(self, entity_name: str, entity_id: str):
        message = f"{entity_name} con ID {entity_id} no encontrado"
        super().__init__(message, "ENTITY_NOT_FOUND")


class ValidationError(DomainException):
    """Excepción lanzada cuando falla la validación de datos."""
    
    def __init__(self, message: str, field: str = None):
        self.field = field
        super().__init__(message, "VALIDATION_ERROR")
