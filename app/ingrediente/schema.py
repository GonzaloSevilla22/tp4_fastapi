"""Schemas Pydantic para Ingrediente."""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


class IngredienteBase(BaseModel):
    nombre: str = Field(..., min_length=1, max_length=100)
    descripcion: Optional[str] = None
    es_alergeno: bool = False


class IngredienteCreate(IngredienteBase):
    pass


class IngredienteUpdate(IngredienteBase):
    pass


class IngredienteOut(IngredienteBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
