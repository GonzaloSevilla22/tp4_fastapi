"""Schemas Pydantic para Producto, ProductoCategoria y ProductoIngrediente."""
from datetime import datetime
from decimal import Decimal
from typing import List, Optional
from pydantic import BaseModel, Field


# ── Producto ──────────────────────────────────────────────────────────────────
class ProductoBase(BaseModel):
    nombre: str = Field(..., min_length=1, max_length=150)
    descripcion: Optional[str] = None
    precio_base: Decimal = Field(..., ge=0, decimal_places=2)
    imagenes_url: List[str] = Field(default_factory=list)
    stock_cantidad: int = Field(default=0, ge=0)
    disponible: bool = True


class ProductoCreate(ProductoBase):
    pass


class ProductoUpdate(ProductoBase):
    pass


class ProductoOut(ProductoBase):
    id: int
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime] = None

    class Config:
        from_attributes = True


# ── ProductoCategoria ─────────────────────────────────────────────────────────
class ProductoCategoriaBase(BaseModel):
    producto_id: int
    categoria_id: int
    es_principal: bool = False


class ProductoCategoriaCreate(ProductoCategoriaBase):
    pass


class ProductoCategoriaOut(ProductoCategoriaBase):
    created_at: datetime

    class Config:
        from_attributes = True


# ── ProductoIngrediente ───────────────────────────────────────────────────────
class ProductoIngredienteBase(BaseModel):
    producto_id: int
    ingrediente_id: int
    es_removible: bool = False


class ProductoIngredienteCreate(ProductoIngredienteBase):
    pass


class ProductoIngredienteOut(ProductoIngredienteBase):
    class Config:
        from_attributes = True
