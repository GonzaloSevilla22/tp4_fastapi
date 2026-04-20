"""Servicio CRUD para Ingrediente."""
from datetime import datetime, timezone
from typing import List, Optional
from sqlalchemy.orm import Session

from app.ingrediente.model import Ingrediente
from app.ingrediente.schema import IngredienteCreate, IngredienteUpdate


def listar(db: Session) -> List[Ingrediente]:
    return db.query(Ingrediente).order_by(Ingrediente.id).all()


def obtener(db: Session, ingrediente_id: int) -> Optional[Ingrediente]:
    return db.query(Ingrediente).filter(Ingrediente.id == ingrediente_id).first()


def crear(db: Session, data: IngredienteCreate) -> Ingrediente:
    nuevo = Ingrediente(**data.model_dump())
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo


def actualizar(db: Session, ingrediente_id: int, data: IngredienteUpdate) -> Optional[Ingrediente]:
    ingrediente = obtener(db, ingrediente_id)
    if ingrediente is None:
        return None
    for campo, valor in data.model_dump(exclude_unset=True).items():
        setattr(ingrediente, campo, valor)
    ingrediente.updated_at = datetime.now(timezone.utc)
    db.commit()
    db.refresh(ingrediente)
    return ingrediente


def eliminar(db: Session, ingrediente_id: int) -> bool:
    ingrediente = obtener(db, ingrediente_id)
    if ingrediente is None:
        return False
    db.delete(ingrediente)
    db.commit()
    return True
