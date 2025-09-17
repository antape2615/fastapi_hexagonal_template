"""Punto de entrada principal de la aplicación."""

import uvicorn
from src.presentation.api.app import create_app
from src.shared.config.settings import settings

# Crear la aplicación
app = create_app()

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.debug,
        log_level=settings.log_level.lower()
    )
