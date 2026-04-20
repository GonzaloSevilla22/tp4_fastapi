"""Modelo SQLAlchemy de Ingrediente."""
from datetime import datetime, timezone
from sqlalchemy import BigInteger, Boolean, Column, DateTime, Text, VARCHAR
from sqlalchemy.orm import relationship

from app.core.database import Base


def _now():
    return datetime.now(timezone.utc)


class Ingrediente(Base):
    __tablename__ = "ingredientes"

    # PK
    id = Column(BigInteger, primary_key=True, index=True)

    # Atributos
    nombre = Column(VARCHAR(100), nullable=False, unique=True)
    descripcion = Column(Text, nullable=True)
    es_alergeno = Column(Boolean, nullable=False, default=False)

    # Auditoría
    created_at = Column(DateTime(timezone=True), nullable=False, default=_now)
    updated_at = Column(DateTime(timezone=True), nullable=False, default=_now, onupdate=_now)

    # Relaciones
    productos = relationship(
        "ProductoIngrediente",
        back_populates="ingrediente",
        cascade="all, delete-orphan",
    )
