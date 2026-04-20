"""Modelos SQLAlchemy de Producto, ProductoCategoria y ProductoIngrediente."""
from datetime import datetime, timezone
from sqlalchemy import (BigInteger, Boolean, Column, DateTime,
                        ForeignKey, Integer, Numeric, SmallInteger, Text, VARCHAR)
from sqlalchemy.dialects.postgresql import ARRAY, TEXT
from sqlalchemy.orm import relationship

from app.core.database import Base


def _now():
    return datetime.now(timezone.utc)


class Producto(Base):
    __tablename__ = "productos"

    # PK
    id = Column(BigInteger, primary_key=True, index=True)

    # Atributos
    nombre = Column(VARCHAR(150), nullable=False)
    descripcion = Column(Text, nullable=True)
    precio_base = Column(Numeric(10, 2), nullable=False)
    # Array de URLs de imágenes (tipo nativo PostgreSQL)
    imagenes_url = Column(ARRAY(TEXT), nullable=False, default=list)
    stock_cantidad = Column(Integer, nullable=False, default=0)
    disponible = Column(Boolean, nullable=False, default=True)

    # Auditoría
    created_at = Column(DateTime(timezone=True), nullable=False, default=_now)
    updated_at = Column(DateTime(timezone=True), nullable=False, default=_now, onupdate=_now)
    deleted_at = Column(DateTime(timezone=True), nullable=True)

    # Relaciones
    categorias = relationship(
        "ProductoCategoria",
        back_populates="producto",
        cascade="all, delete-orphan",
    )
    ingredientes = relationship(
        "ProductoIngrediente",
        back_populates="producto",
        cascade="all, delete-orphan",
    )


class ProductoCategoria(Base):
    """Tabla intermedia Producto ↔ Categoría con campo es_principal."""
    __tablename__ = "producto_categoria"

    # PK compuesta
    producto_id = Column(BigInteger, ForeignKey("productos.id", ondelete="CASCADE"),
                         primary_key=True)
    categoria_id = Column(BigInteger, ForeignKey("categorias.id", ondelete="CASCADE"),
                          primary_key=True)

    # Atributos
    es_principal = Column(Boolean, nullable=False, default=False)

    # Auditoría
    created_at = Column(DateTime(timezone=True), nullable=False, default=_now)

    # Relaciones
    producto = relationship("Producto", back_populates="categorias")
    categoria = relationship("Categoria", back_populates="productos")


class ProductoIngrediente(Base):
    """Tabla intermedia Producto ↔ Ingrediente."""
    __tablename__ = "producto_ingrediente"

    # PK compuesta
    producto_id = Column(BigInteger, ForeignKey("productos.id", ondelete="CASCADE"),
                         primary_key=True)
    ingrediente_id = Column(BigInteger, ForeignKey("ingredientes.id", ondelete="CASCADE"),
                            primary_key=True)

    # Atributos
    es_removible = Column(Boolean, nullable=False, default=False)

    # Relaciones
    producto = relationship("Producto", back_populates="ingredientes")
    ingrediente = relationship("Ingrediente", back_populates="productos")
