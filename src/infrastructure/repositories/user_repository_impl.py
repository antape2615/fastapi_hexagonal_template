"""Implementación concreta del repositorio de usuarios."""

from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from src.domain.entities import User
from src.domain.value_objects import UserId, Email
from src.domain.repositories import UserRepository
from src.infrastructure.database.models import UserModel
from src.shared.utils.logger import get_logger

logger = get_logger(__name__)


class UserRepositoryImpl(UserRepository):
    """Implementación concreta del repositorio de usuarios usando SQLAlchemy."""

    def __init__(self, db_session: Session):
        self._db_session = db_session

    async def save(self, user: User) -> User:
        """Guarda un usuario en el repositorio."""
        try:
            user_model = UserModel(
                id=user.id.value,
                email=user.email.value,
                name=user.name,
                is_active=user.is_active,
                created_at=user.created_at,
                updated_at=user.updated_at,
            )

            self._db_session.add(user_model)
            self._db_session.commit()
            self._db_session.refresh(user_model)

            logger.info("Usuario guardado exitosamente", user_id=str(user.id))
            return self._model_to_entity(user_model)

        except IntegrityError as e:
            self._db_session.rollback()
            logger.error("Error de integridad al guardar usuario", error=str(e))
            raise
        except Exception as e:
            self._db_session.rollback()
            logger.error("Error inesperado al guardar usuario", error=str(e))
            raise

    async def get_by_id(self, user_id: UserId) -> Optional[User]:
        """Obtiene un usuario por su ID."""
        user_model = (
            self._db_session.query(UserModel)
            .filter(UserModel.id == user_id.value)
            .first()
        )

        if user_model:
            logger.info("Usuario encontrado por ID", user_id=str(user_id))
            return self._model_to_entity(user_model)

        logger.info("Usuario no encontrado por ID", user_id=str(user_id))
        return None

    async def get_by_email(self, email: Email) -> Optional[User]:
        """Obtiene un usuario por su email."""
        user_model = (
            self._db_session.query(UserModel)
            .filter(UserModel.email == email.value)
            .first()
        )

        if user_model:
            logger.info("Usuario encontrado por email", email=email.value)
            return self._model_to_entity(user_model)

        logger.info("Usuario no encontrado por email", email=email.value)
        return None

    async def get_all(self, skip: int = 0, limit: int = 100) -> List[User]:
        """Obtiene todos los usuarios con paginación."""
        user_models = (
            self._db_session.query(UserModel)
            .offset(skip)
            .limit(limit)
            .all()
        )

        users = [self._model_to_entity(model) for model in user_models]
        logger.info(
            "Usuarios obtenidos", count=len(users), skip=skip, limit=limit
        )
        return users

    async def update(self, user: User) -> User:
        """Actualiza un usuario existente."""
        try:
            user_model = (
                self._db_session.query(UserModel)
                .filter(UserModel.id == user.id.value)
                .first()
            )

            if not user_model:
                logger.warning(
                    "Usuario no encontrado para actualizar", user_id=str(user.id)
                )
                return user

            user_model.email = user.email.value
            user_model.name = user.name
            user_model.is_active = user.is_active
            user_model.updated_at = user.updated_at

            self._db_session.commit()
            self._db_session.refresh(user_model)

            logger.info("Usuario actualizado exitosamente", user_id=str(user.id))
            return self._model_to_entity(user_model)

        except IntegrityError as e:
            self._db_session.rollback()
            logger.error(
                "Error de integridad al actualizar usuario", error=str(e)
            )
            raise
        except Exception as e:
            self._db_session.rollback()
            logger.error(
                "Error inesperado al actualizar usuario", error=str(e)
            )
            raise

    async def delete(self, user_id: UserId) -> bool:
        """Elimina un usuario por su ID."""
        try:
            user_model = (
                self._db_session.query(UserModel)
                .filter(UserModel.id == user_id.value)
                .first()
            )

            if not user_model:
                logger.warning(
                    "Usuario no encontrado para eliminar", user_id=str(user_id)
                )
                return False

            self._db_session.delete(user_model)
            self._db_session.commit()

            logger.info("Usuario eliminado exitosamente", user_id=str(user_id))
            return True

        except Exception as e:
            self._db_session.rollback()
            logger.error(
                "Error al eliminar usuario",
                error=str(e),
                user_id=str(user_id)
            )
            raise

    async def exists_by_email(self, email: Email) -> bool:
        """Verifica si existe un usuario con el email dado."""
        exists = (
            self._db_session.query(UserModel)
            .filter(UserModel.email == email.value)
            .first() is not None
        )

        logger.info(
            "Verificación de existencia por email",
            email=email.value,
            exists=exists
        )
        return exists

    async def count(self) -> int:
        """Cuenta el total de usuarios."""
        count = self._db_session.query(UserModel).count()
        logger.info("Conteo de usuarios", count=count)
        return count

    def _model_to_entity(self, model: UserModel) -> User:
        """Convierte un modelo SQLAlchemy a una entidad del dominio."""
        return User(
            user_id=UserId(model.id),
            email=Email(model.email),
            name=model.name,
            is_active=model.is_active,
            created_at=model.created_at,
            updated_at=model.updated_at,
        )
