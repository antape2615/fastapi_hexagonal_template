"""Contenedor de inyección de dependencias simplificado."""

from dependency_injector import containers, providers
from sqlalchemy.orm import Session
from src.infrastructure.database.connection import SessionLocal
from src.infrastructure.repositories import UserRepositoryImpl
from src.application.user_service import UserService
from src.presentation.controllers import UserController


class Container(containers.DeclarativeContainer):
    """Contenedor principal de inyección de dependencias."""
    
    # Configuración
    config = providers.Configuration()
    
    # Base de datos
    db_session = providers.Singleton(SessionLocal)
    
    # Repositorios
    user_repository = providers.Factory(
        UserRepositoryImpl,
        db_session=db_session
    )
    
    # Servicios
    user_service = providers.Factory(
        UserService,
        user_repository=user_repository
    )
    
    # Controladores
    user_controller = providers.Factory(
        UserController,
        user_service=user_service
    )


# Instancia global del contenedor
container = Container()
