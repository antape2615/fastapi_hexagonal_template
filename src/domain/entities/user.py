"""Entidad User del dominio simplificada."""

from datetime import datetime
from typing import Optional
from src.domain.exceptions import ValidationError
from src.domain.value_objects import UserId, Email


class User:
    """Entidad User que representa un usuario en el dominio."""
    
    def __init__(
        self,
        user_id: UserId,
        email: Email,
        name: str,
        is_active: bool = True,
        created_at: Optional[datetime] = None,
        updated_at: Optional[datetime] = None,
    ):
        self.id = user_id
        self.email = email
        self.name = self._validate_name(name)
        self.is_active = is_active
        self.created_at = created_at or datetime.utcnow()
        self.updated_at = updated_at or datetime.utcnow()
    
    def update_name(self, new_name: str) -> None:
        """Actualiza el nombre del usuario."""
        self.name = self._validate_name(new_name)
        self.updated_at = datetime.utcnow()
    
    def update_email(self, new_email: Email) -> None:
        """Actualiza el email del usuario."""
        self.email = new_email
        self.updated_at = datetime.utcnow()
    
    def activate(self) -> None:
        """Activa el usuario."""
        self.is_active = True
        self.updated_at = datetime.utcnow()
    
    def deactivate(self) -> None:
        """Desactiva el usuario."""
        self.is_active = False
        self.updated_at = datetime.utcnow()
    
    
    def _validate_name(self, name: str) -> str:
        """Valida el nombre del usuario."""
        if not name or not isinstance(name, str):
            raise ValidationError("El nombre no puede estar vacío")
        
        name = name.strip()
        if len(name) < 2:
            raise ValidationError("El nombre debe tener al menos 2 caracteres")
        
        if len(name) > 100:
            raise ValidationError("El nombre no puede tener más de 100 caracteres")
        
        return name
    
    def __eq__(self, other) -> bool:
        """Compara dos usuarios por ID."""
        if not isinstance(other, User):
            return False
        return self.id == other.id
    
    def __hash__(self) -> int:
        """Hash del usuario para usar en sets y diccionarios."""
        return hash(self.id)
    
    def __repr__(self) -> str:
        """Representación para debugging."""
        return f"User(id={self.id}, email={self.email}, name='{self.name}')"
