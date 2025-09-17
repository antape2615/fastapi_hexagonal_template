"""Esquemas Pydantic para usuarios."""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr, Field


class UserCreateRequest(BaseModel):
    """Esquema para crear un usuario."""
    email: EmailStr = Field(..., description="Email del usuario")
    name: str = Field(
        ..., min_length=2, max_length=100, description="Nombre del usuario"
    )

    class Config:
        json_schema_extra = {
            "example": {
                "email": "usuario@ejemplo.com",
                "name": "Juan Pérez"
            }
        }


class UserUpdateRequest(BaseModel):
    """Esquema para actualizar un usuario."""
    name: Optional[str] = Field(
        None, min_length=2, max_length=100, description="Nombre del usuario"
    )
    email: Optional[EmailStr] = Field(None, description="Email del usuario")

    class Config:
        json_schema_extra = {
            "example": {
                "name": "Juan Carlos Pérez",
                "email": "juan.carlos@ejemplo.com"
            }
        }


class UserResponse(BaseModel):
    """Esquema de respuesta para un usuario."""
    id: str = Field(..., description="ID único del usuario")
    email: str = Field(..., description="Email del usuario")
    name: str = Field(..., description="Nombre del usuario")
    is_active: bool = Field(..., description="Estado activo del usuario")
    created_at: datetime = Field(..., description="Fecha de creación")
    updated_at: datetime = Field(..., description="Fecha de última actualización")

    class Config:
        from_attributes = True
        json_schema_extra = {
            "example": {
                "id": "123e4567-e89b-12d3-a456-426614174000",
                "email": "usuario@ejemplo.com",
                "name": "Juan Pérez",
                "is_active": True,
                "created_at": "2023-01-01T00:00:00Z",
                "updated_at": "2023-01-01T00:00:00Z"
            }
        }


class UserListResponse(BaseModel):
    """Esquema de respuesta para lista de usuarios."""
    users: list[UserResponse] = Field(..., description="Lista de usuarios")
    total: int = Field(..., description="Total de usuarios")
    skip: int = Field(..., description="Número de usuarios omitidos")
    limit: int = Field(..., description="Límite de usuarios por página")

    class Config:
        json_schema_extra = {
            "example": {
                "users": [
                    {
                        "id": "123e4567-e89b-12d3-a456-426614174000",
                        "email": "usuario@ejemplo.com",
                        "name": "Juan Pérez",
                        "is_active": True,
                        "created_at": "2023-01-01T00:00:00Z",
                        "updated_at": "2023-01-01T00:00:00Z"
                    }
                ],
                "total": 1,
                "skip": 0,
                "limit": 100
            }
        }
