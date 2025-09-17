"""Servicio de usuarios simplificado."""

import uuid
from typing import List, Optional
from src.domain.entities import User
from src.domain.repositories import UserRepository
from src.domain.exceptions import UserNotFoundError, UserAlreadyExistsError
from src.shared.utils.logger import get_logger

logger = get_logger(__name__)


class UserService:
    """Servicio de usuarios que maneja toda la lógica de negocio."""
    
    def __init__(self, user_repository: UserRepository):
        self._user_repository = user_repository
    
    async def create_user(self, email: str, name: str) -> User:
        """Crea un nuevo usuario."""
        logger.info("Creando usuario", email=email, name=name)
        
        # Verificar si el usuario ya existe
        existing_user = await self._user_repository.get_by_email(email)
        if existing_user:
            raise UserAlreadyExistsError(email)
        
        # Crear nuevo usuario
        user_id = str(uuid.uuid4())
        user = User(
            user_id=user_id,
            email=email,
            name=name
        )
        
        # Guardar en repositorio
        saved_user = await self._user_repository.save(user)
        
        logger.info("Usuario creado exitosamente", user_id=saved_user.id)
        return saved_user
    
    async def get_user_by_id(self, user_id: str) -> User:
        """Obtiene un usuario por ID."""
        logger.info("Obteniendo usuario por ID", user_id=user_id)
        
        user = await self._user_repository.get_by_id(user_id)
        if not user:
            raise UserNotFoundError(user_id)
        
        return user
    
    async def get_user_by_email(self, email: str) -> User:
        """Obtiene un usuario por email."""
        logger.info("Obteniendo usuario por email", email=email)
        
        user = await self._user_repository.get_by_email(email)
        if not user:
            raise UserNotFoundError(email)
        
        return user
    
    async def get_all_users(self, skip: int = 0, limit: int = 100) -> List[User]:
        """Obtiene todos los usuarios con paginación."""
        logger.info("Obteniendo todos los usuarios", skip=skip, limit=limit)
        
        users = await self._user_repository.get_all(skip=skip, limit=limit)
        return users
    
    async def update_user(self, user_id: str, name: Optional[str] = None, email: Optional[str] = None) -> User:
        """Actualiza un usuario."""
        logger.info("Actualizando usuario", user_id=user_id, name=name, email=email)
        
        user = await self._user_repository.get_by_id(user_id)
        if not user:
            raise UserNotFoundError(user_id)
        
        # Actualizar campos si se proporcionan
        if name is not None:
            user.update_name(name)
        
        if email is not None:
            # Verificar que el nuevo email no esté en uso por otro usuario
            existing_user = await self._user_repository.get_by_email(email)
            if existing_user and existing_user.id != user.id:
                raise UserAlreadyExistsError(email)
            user.update_email(email)
        
        # Guardar cambios
        updated_user = await self._user_repository.update(user)
        
        logger.info("Usuario actualizado exitosamente", user_id=user_id)
        return updated_user
    
    async def delete_user(self, user_id: str) -> bool:
        """Elimina un usuario."""
        logger.info("Eliminando usuario", user_id=user_id)
        
        user = await self._user_repository.get_by_id(user_id)
        if not user:
            raise UserNotFoundError(user_id)
        
        success = await self._user_repository.delete(user_id)
        
        if success:
            logger.info("Usuario eliminado exitosamente", user_id=user_id)
        else:
            logger.warning("No se pudo eliminar el usuario", user_id=user_id)
        
        return success
    
    async def activate_user(self, user_id: str) -> User:
        """Activa un usuario."""
        logger.info("Activando usuario", user_id=user_id)
        
        user = await self._user_repository.get_by_id(user_id)
        if not user:
            raise UserNotFoundError(user_id)
        
        user.activate()
        updated_user = await self._user_repository.update(user)
        
        logger.info("Usuario activado exitosamente", user_id=user_id)
        return updated_user
    
    async def deactivate_user(self, user_id: str) -> User:
        """Desactiva un usuario."""
        logger.info("Desactivando usuario", user_id=user_id)
        
        user = await self._user_repository.get_by_id(user_id)
        if not user:
            raise UserNotFoundError(user_id)
        
        user.deactivate()
        updated_user = await self._user_repository.update(user)
        
        logger.info("Usuario desactivado exitosamente", user_id=user_id)
        return updated_user
