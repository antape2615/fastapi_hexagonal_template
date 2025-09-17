"""Controlador para usuarios simplificado."""

from fastapi import APIRouter, HTTPException, Query
from src.application.user_service import UserService
from src.presentation.schemas import (
    UserCreateRequest,
    UserUpdateRequest,
    UserResponse,
    UserListResponse,
)
from src.shared.utils.logger import get_logger

logger = get_logger(__name__)


class UserController:
    """Controlador para manejar las peticiones HTTP de usuarios."""

    def __init__(self, user_service: UserService):
        self._user_service = user_service
        self.router = APIRouter(prefix="/users", tags=["users"])
        self._setup_routes()

    def _setup_routes(self):
        """Configura las rutas del controlador."""

        @self.router.post("/", response_model=UserResponse, status_code=201)
        async def create_user(user_data: UserCreateRequest):
            """Crea un nuevo usuario."""
            try:
                logger.info("Creando usuario", email=user_data.email)
                user = await self._user_service.create_user(
                    email=user_data.email,
                    name=user_data.name
                )
                return self._entity_to_response(user)
            except Exception as e:
                logger.error("Error al crear usuario", error=str(e))
                raise HTTPException(status_code=400, detail=str(e))

        @self.router.get("/{user_id}", response_model=UserResponse)
        async def get_user(user_id: str):
            """Obtiene un usuario por ID."""
            try:
                logger.info("Obteniendo usuario", user_id=user_id)
                user = await self._user_service.get_user_by_id(user_id)
                return self._entity_to_response(user)
            except Exception as e:
                logger.error("Error al obtener usuario", error=str(e), user_id=user_id)
                if "no encontrado" in str(e).lower():
                    raise HTTPException(status_code=404, detail="Usuario no encontrado")
                raise HTTPException(status_code=400, detail=str(e))

        @self.router.get("/", response_model=UserListResponse)
        async def get_users(
            skip: int = Query(
                0, ge=0, description="Número de usuarios a omitir"
            ),
            limit: int = Query(
                100, ge=1, le=1000,
                description="Número máximo de usuarios a retornar"
            )
        ):
            """Obtiene todos los usuarios con paginación."""
            try:
                logger.info("Obteniendo usuarios", skip=skip, limit=limit)
                users = await self._user_service.get_all_users(skip=skip, limit=limit)
                # En una implementación real, esto vendría del repositorio
                total = len(users)

                return UserListResponse(
                    users=[self._entity_to_response(user) for user in users],
                    total=total,
                    skip=skip,
                    limit=limit
                )
            except Exception as e:
                logger.error(
                    "Error al obtener usuarios", error=str(e)
                )
                raise HTTPException(status_code=400, detail=str(e))

        @self.router.put("/{user_id}", response_model=UserResponse)
        async def update_user(user_id: str, user_data: UserUpdateRequest):
            """Actualiza un usuario."""
            try:
                logger.info("Actualizando usuario", user_id=user_id)
                user = await self._user_service.update_user(
                    user_id=user_id,
                    name=user_data.name,
                    email=user_data.email
                )
                return self._entity_to_response(user)
            except Exception as e:
                logger.error(
                    "Error al actualizar usuario",
                    error=str(e),
                    user_id=user_id
                )
                if "no encontrado" in str(e).lower():
                    raise HTTPException(status_code=404, detail="Usuario no encontrado")
                raise HTTPException(status_code=400, detail=str(e))

        @self.router.delete("/{user_id}", status_code=204)
        async def delete_user(user_id: str):
            """Elimina un usuario."""
            try:
                logger.info("Eliminando usuario", user_id=user_id)
                success = await self._user_service.delete_user(user_id)
                if not success:
                    raise HTTPException(status_code=404, detail="Usuario no encontrado")
            except Exception as e:
                logger.error(
                    "Error al eliminar usuario",
                    error=str(e),
                    user_id=user_id
                )
                if "no encontrado" in str(e).lower():
                    raise HTTPException(status_code=404, detail="Usuario no encontrado")
                raise HTTPException(status_code=400, detail=str(e))

        @self.router.patch("/{user_id}/activate", response_model=UserResponse)
        async def activate_user(user_id: str):
            """Activa un usuario."""
            try:
                logger.info("Activando usuario", user_id=user_id)
                user = await self._user_service.activate_user(user_id)
                return self._entity_to_response(user)
            except Exception as e:
                logger.error(
                    "Error al activar usuario",
                    error=str(e),
                    user_id=user_id
                )
                if "no encontrado" in str(e).lower():
                    raise HTTPException(status_code=404, detail="Usuario no encontrado")
                raise HTTPException(status_code=400, detail=str(e))

        @self.router.patch("/{user_id}/deactivate", response_model=UserResponse)
        async def deactivate_user(user_id: str):
            """Desactiva un usuario."""
            try:
                logger.info("Desactivando usuario", user_id=user_id)
                user = await self._user_service.deactivate_user(user_id)
                return self._entity_to_response(user)
            except Exception as e:
                logger.error(
                    "Error al desactivar usuario",
                    error=str(e),
                    user_id=user_id
                )
                if "no encontrado" in str(e).lower():
                    raise HTTPException(status_code=404, detail="Usuario no encontrado")
                raise HTTPException(status_code=400, detail=str(e))

    def _entity_to_response(self, user) -> UserResponse:
        """Convierte una entidad de usuario a un esquema de respuesta."""
        return UserResponse(
            id=str(user.id),
            email=user.email.value,
            name=user.name,
            is_active=user.is_active,
            created_at=user.created_at,
            updated_at=user.updated_at
        )
