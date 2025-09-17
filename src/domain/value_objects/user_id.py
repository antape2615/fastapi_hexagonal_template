"""Value object para el ID de usuario."""

import uuid
from typing import Union
from src.domain.exceptions import ValidationError


class UserId:
    """Value object que representa el ID único de un usuario."""

    def __init__(self, value: Union[str, uuid.UUID]):
        """Inicializa el UserId con validación."""
        if isinstance(value, uuid.UUID):
            self._value = str(value)
        elif isinstance(value, str):
            self._value = self._validate_uuid(value)
        else:
            raise ValidationError(
                "El ID de usuario debe ser un UUID válido"
            )

    @property
    def value(self) -> str:
        """Retorna el valor del ID como string."""
        return self._value

    def _validate_uuid(self, value: str) -> str:
        """Valida que el string sea un UUID válido."""
        try:
            uuid.UUID(value)
            return value
        except ValueError:
            raise ValidationError(
                "El ID de usuario debe ser un UUID válido"
            )

    def __eq__(self, other) -> bool:
        """Compara dos UserId por valor."""
        if not isinstance(other, UserId):
            return False
        return self._value == other._value

    def __hash__(self) -> int:
        """Hash del UserId para usar en sets y diccionarios."""
        return hash(self._value)

    def __str__(self) -> str:
        """Representación string del UserId."""
        return self._value

    def __repr__(self) -> str:
        """Representación para debugging."""
        return f"UserId('{self._value}')"

    @classmethod
    def generate(cls) -> "UserId":
        """Genera un nuevo UserId único."""
        return cls(uuid.uuid4())
