"""Servicio CRUD para Producto, ProductoCategoria y ProductoIngrediente."""
from datetime import datetime, timezone
from typing import List, Optional
from sqlalchemy.orm import Session

from app.producto.model import Producto, ProductoCategoria, ProductoIngrediente
from app.producto.schema import (ProductoCreate, ProductoUpdate,
                                  ProductoCategoriaCreate, ProductoIngredienteCreate)


def _now():
    return datetime.now(timezone.utc)


# ── Producto ──────────────────────────────────────────────────────────────────
def _activos(db: Session):
    return db.query(Producto).filter(Producto.deleted_at.is_(None))


def listar_productos(db: Session) -> List[Producto]:
    return _activos(db).order_by(Producto.id).all()


def obtener_producto(db: Session, producto_id: int) -> Optional[Producto]:
    return _activos(db).filter(Producto.id == producto_id).first()


def crear_producto(db: Session, data: ProductoCreate) -> Producto:
    nuevo = Producto(**data.model_dump())
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo


def actualizar_producto(db: Session, producto_id: int, data: ProductoUpdate) -> Optional[Producto]:
    producto = obtener_producto(db, producto_id)
    if producto is None:
        return None
    for campo, valor in data.model_dump(exclude_unset=True).items():
        setattr(producto, campo, valor)
    producto.updated_at = _now()
    db.commit()
    db.refresh(producto)
    return producto


def eliminar_producto(db: Session, producto_id: int) -> bool:
    producto = obtener_producto(db, producto_id)
    if producto is None:
        return False
    producto.deleted_at = _now()
    db.commit()
    return True


# ── ProductoCategoria ─────────────────────────────────────────────────────────
def listar_asociaciones(db: Session) -> List[ProductoCategoria]:
    return db.query(ProductoCategoria).all()


def obtener_asociacion(db: Session, producto_id: int, categoria_id: int):
    return (db.query(ProductoCategoria)
            .filter(ProductoCategoria.producto_id == producto_id,
                    ProductoCategoria.categoria_id == categoria_id)
            .first())


def crear_asociacion(db: Session, data: ProductoCategoriaCreate) -> Optional[ProductoCategoria]:
    if obtener_asociacion(db, data.producto_id, data.categoria_id):
        return None
    asoc = ProductoCategoria(**data.model_dump())
    db.add(asoc)
    db.commit()
    db.refresh(asoc)
    return asoc


def eliminar_asociacion(db: Session, producto_id: int, categoria_id: int) -> bool:
    asoc = obtener_asociacion(db, producto_id, categoria_id)
    if asoc is None:
        return False
    db.delete(asoc)
    db.commit()
    return True


# ── ProductoIngrediente ───────────────────────────────────────────────────────
def listar_ingredientes_producto(db: Session, producto_id: int) -> List[ProductoIngrediente]:
    return (db.query(ProductoIngrediente)
            .filter(ProductoIngrediente.producto_id == producto_id)
            .all())


def crear_ingrediente_producto(db: Session, data: ProductoIngredienteCreate) -> Optional[ProductoIngrediente]:
    existente = (db.query(ProductoIngrediente)
                 .filter(ProductoIngrediente.producto_id == data.producto_id,
                         ProductoIngrediente.ingrediente_id == data.ingrediente_id)
                 .first())
    if existente:
        return None
    pi = ProductoIngrediente(**data.model_dump())
    db.add(pi)
    db.commit()
    db.refresh(pi)
    return pi


def eliminar_ingrediente_producto(db: Session, producto_id: int, ingrediente_id: int) -> bool:
    pi = (db.query(ProductoIngrediente)
          .filter(ProductoIngrediente.producto_id == producto_id,
                  ProductoIngrediente.ingrediente_id == ingrediente_id)
          .first())
    if pi is None:
        return False
    db.delete(pi)
    db.commit()
    return True
