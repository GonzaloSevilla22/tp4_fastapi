"""Modelo SQLAlchemy de Categoría (actualizado con campos del diagrama)."""
from datetime import datetime, timezone
from sqlalchemy import BigInteger, Boolean, Column, DateTime, ForeignKey, Integer, Text, VARCHAR
from sqlalchemy.orm import relationship

from app.core.database import Base


def _now():
    return datetime.now(timezone.utc)


class Categoria(Base):
    __tablename__ = "categorias"

    # PK
    id = Column(BigInteger, primary_key=True, index=True)

    # FK auto-referencia (categoría padre)
    parent_id = Column(BigInteger, ForeignKey("categorias.id", ondelete="SET NULL"), nullable=True)

    # Atributos
    nombre = Column(VARCHAR(100), nullable=False, unique=True)
    descripcion = Column(Text, nullable=True)
    imagen_url = Column(Text, nullable=True)

    # Auditoría
    created_at = Column(DateTime(timezone=True), nullable=False, default=_now)
    updated_at = Column(DateTime(timezone=True), nullable=False, default=_now, onupdate=_now)
    deleted_at = Column(DateTime(timezone=True), nullable=True)

    # Relaciones
    hijos = relationship("Categoria", backref="padre", remote_side=[id])
    productos = relationship(
        "ProductoCategoria",
        back_populates="categoria",
        cascade="all, delete-orphan",
    )
