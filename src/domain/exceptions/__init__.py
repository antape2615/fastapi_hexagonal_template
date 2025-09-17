"""Excepciones del dominio."""

from .base_exceptions import (
    DomainException,
    EntityNotFoundError,
    ValidationError
)
from .user_exceptions import (
    UserNotFoundError,
    UserAlreadyExistsError,
    InvalidEmailError
)

__all__ = [
    "DomainException",
    "EntityNotFoundError",
    "ValidationError",
    "UserNotFoundError",
    "UserAlreadyExistsError",
    "InvalidEmailError",
]
