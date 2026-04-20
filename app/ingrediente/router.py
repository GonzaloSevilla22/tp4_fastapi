"""Endpoints REST para Ingrediente con respuestas estandarizadas."""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.response import StandardResponse, ok, created, deleted
from app.ingrediente import service
from app.ingrediente.schema import IngredienteCreate, IngredienteOut, IngredienteUpdate

router = APIRouter(prefix="/ingredientes", tags=["Ingredientes"])


@router.get("/", response_model=StandardResponse)
def listar_ingredientes(db: Session = Depends(get_db)):
    data = service.listar(db)
    return ok(data=[IngredienteOut.model_validate(i) for i in data],
              message=f"{len(data)} ingrediente(s) encontrado(s)")


@router.get("/{ingrediente_id}", response_model=StandardResponse)
def obtener_ingrediente(ingrediente_id: int, db: Session = Depends(get_db)):
    ingrediente = service.obtener(db, ingrediente_id)
    if ingrediente is None:
        raise HTTPException(status_code=404, detail="Ingrediente no encontrado")
    return ok(data=IngredienteOut.model_validate(ingrediente))


@router.post("/", response_model=StandardResponse, status_code=status.HTTP_201_CREATED)
def crear_ingrediente(data: IngredienteCreate, db: Session = Depends(get_db)):
    nuevo = service.crear(db, data)
    return created(data=IngredienteOut.model_validate(nuevo),
                   message="Ingrediente creado exitosamente")


@router.put("/{ingrediente_id}", response_model=StandardResponse)
def actualizar_ingrediente(ingrediente_id: int, data: IngredienteUpdate,
                           db: Session = Depends(get_db)):
    ingrediente = service.actualizar(db, ingrediente_id, data)
    if ingrediente is None:
        raise HTTPException(status_code=404, detail="Ingrediente no encontrado")
    return ok(data=IngredienteOut.model_validate(ingrediente),
              message="Ingrediente actualizado exitosamente")


@router.delete("/{ingrediente_id}", response_model=StandardResponse)
def eliminar_ingrediente(ingrediente_id: int, db: Session = Depends(get_db)):
    ok_ = service.eliminar(db, ingrediente_id)
    if not ok_:
        raise HTTPException(status_code=404, detail="Ingrediente no encontrado")
    return deleted(message="Ingrediente eliminado exitosamente")
