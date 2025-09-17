"""Value object para el email de usuario."""

import re
from typing import Union
from src.domain.exceptions import ValidationError


class Email:
    """Value object que representa el email de un usuario."""
    
    EMAIL_REGEX = re.compile(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$')
    
    def __init__(self, value: Union[str, "Email"]):
        """Inicializa el Email con validación."""
        if isinstance(value, Email):
            self._value = value._value
        elif isinstance(value, str):
            self._value = self._validate_email(value)
        else:
            raise ValidationError("El email debe ser un string válido")
    
    @property
    def value(self) -> str:
        """Retorna el valor del email como string."""
        return self._value
    
    def _validate_email(self, value: str) -> str:
        """Valida el formato del email."""
        if not value or not isinstance(value, str):
            raise ValidationError("El email no puede estar vacío")
        
        email = value.strip().lower()
        if not email:
            raise ValidationError("El email no puede estar vacío")
        
        if len(email) > 254:  # RFC 5321 limit
            raise ValidationError("El email no puede tener más de 254 caracteres")
        
        if not self.EMAIL_REGEX.match(email):
            raise ValidationError("El formato del email no es válido")
        
        return email
    
    def __eq__(self, other) -> bool:
        """Compara dos Email por valor."""
        if not isinstance(other, Email):
            return False
        return self._value == other._value
    
    def __hash__(self) -> int:
        """Hash del Email para usar en sets y diccionarios."""
        return hash(self._value)
    
    def __str__(self) -> str:
        """Representación string del Email."""
        return self._value
    
    def __repr__(self) -> str:
        """Representación para debugging."""
        return f"Email('{self._value}')"
