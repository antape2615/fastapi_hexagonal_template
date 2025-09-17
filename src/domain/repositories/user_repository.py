"""Interfaz del repositorio de usuarios simplificada."""

from abc import ABC, abstractmethod
from typing import List, Optional
from src.domain.entities import User


class UserRepository(ABC):
    """Interfaz abstracta para el repositorio de usuarios."""
    
    @abstractmethod
    async def save(self, user: User) -> User:
        """Guarda un usuario en el repositorio."""
        pass
    
    @abstractmethod
    async def get_by_id(self, user_id: str) -> Optional[User]:
        """Obtiene un usuario por su ID."""
        pass
    
    @abstractmethod
    async def get_by_email(self, email: str) -> Optional[User]:
        """Obtiene un usuario por su email."""
        pass
    
    @abstractmethod
    async def get_all(self, skip: int = 0, limit: int = 100) -> List[User]:
        """Obtiene todos los usuarios con paginación."""
        pass
    
    @abstractmethod
    async def update(self, user: User) -> User:
        """Actualiza un usuario existente."""
        pass
    
    @abstractmethod
    async def delete(self, user_id: str) -> bool:
        """Elimina un usuario por su ID."""
        pass
    
    @abstractmethod
    async def exists_by_email(self, email: str) -> bool:
        """Verifica si existe un usuario con el email dado."""
        pass
