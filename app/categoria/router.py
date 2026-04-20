"""Endpoints REST para Categoría con respuestas estandarizadas."""
from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.response import StandardResponse, ok, created, deleted
from app.categoria import service
from app.categoria.schema import CategoriaCreate, CategoriaOut, CategoriaUpdate

router = APIRouter(prefix="/categorias", tags=["Categorías"])


@router.get("/", response_model=StandardResponse)
def listar_categorias(db: Session = Depends(get_db)):
    data = service.listar(db)
    return ok(data=[CategoriaOut.model_validate(c) for c in data],
              message=f"{len(data)} categoría(s) encontrada(s)")


@router.get("/{categoria_id}", response_model=StandardResponse)
def obtener_categoria(categoria_id: int, db: Session = Depends(get_db)):
    categoria = service.obtener(db, categoria_id)
    if categoria is None:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")
    return ok(data=CategoriaOut.model_validate(categoria))


@router.post("/", response_model=StandardResponse, status_code=status.HTTP_201_CREATED)
def crear_categoria(data: CategoriaCreate, db: Session = Depends(get_db)):
    nueva = service.crear(db, data)
    return created(data=CategoriaOut.model_validate(nueva),
                   message="Categoría creada exitosamente")


@router.put("/{categoria_id}", response_model=StandardResponse)
def actualizar_categoria(categoria_id: int, data: CategoriaUpdate,
                         db: Session = Depends(get_db)):
    categoria = service.actualizar(db, categoria_id, data)
    if categoria is None:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")
    return ok(data=CategoriaOut.model_validate(categoria),
              message="Categoría actualizada exitosamente")


@router.delete("/{categoria_id}", response_model=StandardResponse)
def eliminar_categoria(categoria_id: int, db: Session = Depends(get_db)):
    ok_ = service.eliminar(db, categoria_id)
    if not ok_:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")
    return deleted(message="Categoría eliminada exitosamente")
