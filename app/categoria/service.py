"""Servicio CRUD para Categoría con soft delete."""
from datetime import datetime, timezone
from typing import List, Optional
from sqlalchemy.orm import Session

from app.categoria.model import Categoria
from app.categoria.schema import CategoriaCreate, CategoriaUpdate


def _activas(db: Session):
    """Query base que excluye registros con soft delete."""
    return db.query(Categoria).filter(Categoria.deleted_at.is_(None))


def listar(db: Session) -> List[Categoria]:
    return _activas(db).order_by(Categoria.id).all()


def obtener(db: Session, categoria_id: int) -> Optional[Categoria]:
    return _activas(db).filter(Categoria.id == categoria_id).first()


def crear(db: Session, data: CategoriaCreate) -> Categoria:
    nueva = Categoria(**data.model_dump())
    db.add(nueva)
    db.commit()
    db.refresh(nueva)
    return nueva


def actualizar(db: Session, categoria_id: int, data: CategoriaUpdate) -> Optional[Categoria]:
    categoria = obtener(db, categoria_id)
    if categoria is None:
        return None
    for campo, valor in data.model_dump(exclude_unset=True).items():
        setattr(categoria, campo, valor)
    categoria.updated_at = datetime.now(timezone.utc)
    db.commit()
    db.refresh(categoria)
    return categoria


def eliminar(db: Session, categoria_id: int) -> bool:
    """Soft delete: setea deleted_at en lugar de borrar el registro."""
    categoria = obtener(db, categoria_id)
    if categoria is None:
        return False
    categoria.deleted_at = datetime.now(timezone.utc)
    db.commit()
    return True
