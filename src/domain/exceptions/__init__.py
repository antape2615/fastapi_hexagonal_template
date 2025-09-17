"""Excepciones del dominio."""

from .base_exceptions import DomainException, EntityNotFoundError, ValidationError
from .user_exceptions import (
    InvalidEmailError,
    UserAlreadyExistsError,
    UserNotFoundError,
)

__all__ = [
    "DomainException",
    "EntityNotFoundError",
    "ValidationError",
    "UserNotFoundError",
    "UserAlreadyExistsError",
    "InvalidEmailError",
]
