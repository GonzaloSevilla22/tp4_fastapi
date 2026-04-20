"""Respuestas estandarizadas para todos los endpoints."""
from typing import Any, Optional
from pydantic import BaseModel


class StandardResponse(BaseModel):
    """Envelope de respuesta uniforme para toda la API."""
    success: bool
    message: str
    data: Optional[Any] = None


def ok(data: Any = None, message: str = "OK") -> StandardResponse:
    return StandardResponse(success=True, message=message, data=data)


def created(data: Any, message: str = "Creado exitosamente") -> StandardResponse:
    return StandardResponse(success=True, message=message, data=data)


def deleted(message: str = "Eliminado exitosamente") -> StandardResponse:
    return StandardResponse(success=True, message=message, data=None)


def error(message: str, data: Any = None) -> StandardResponse:
    return StandardResponse(success=False, message=message, data=data)
