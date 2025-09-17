"""Configuración principal de la aplicación FastAPI."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.shared.config.settings import settings
from src.shared.utils.logger import configure_logging, get_logger

# Configurar logging
configure_logging()
logger = get_logger(__name__)


def create_app() -> FastAPI:
    """Crea y configura la aplicación FastAPI."""
    
    app = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        description="API robusta con arquitectura hexagonal",
        docs_url="/docs" if settings.debug else None,
        redoc_url="/redoc" if settings.debug else None,
    )
    
    # Configurar CORS
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.allowed_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    # Middleware de logging
    @app.middleware("http")
    async def log_requests(request, call_next):
        logger.info(
            "Request recibida",
            method=request.method,
            url=str(request.url),
            client_ip=request.client.host if request.client else None
        )
        
        response = await call_next(request)
        
        logger.info(
            "Response enviada",
            status_code=response.status_code,
            method=request.method,
            url=str(request.url)
        )
        
        return response
    
    # Rutas de salud
    @app.get("/health")
    async def health_check():
        """Endpoint de verificación de salud."""
        return {
            "status": "healthy",
            "app_name": settings.app_name,
            "version": settings.app_version,
            "environment": settings.environment
        }
    
    # Configurar inyección de dependencias
    from src.shared.container import container
    from dependency_injector.wiring import Provide, inject
    
    # Configurar el contenedor
    container.wire(modules=[
        "src.presentation.controllers.user_controller",
        "src.application.user_service",
        "src.infrastructure.repositories.user_repository_impl",
    ])
    
    # Rutas de la API
    from src.presentation.controllers import UserController
    
    # Crear controlador usando inyección de dependencias
    user_controller = container.user_controller()
    app.include_router(user_controller.router, prefix="/api/v1")
    
    logger.info("Aplicación FastAPI configurada exitosamente")
    return app
