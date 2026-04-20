"""Endpoints REST para Producto, ProductoCategoria y ProductoIngrediente."""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.response import StandardResponse, ok, created, deleted
from app.producto import service
from app.producto.schema import (ProductoCreate, ProductoOut, ProductoUpdate,
                                  ProductoCategoriaCreate, ProductoCategoriaOut,
                                  ProductoIngredienteCreate, ProductoIngredienteOut)

router = APIRouter()

# ── Producto ──────────────────────────────────────────────────────────────────
productos_router = APIRouter(prefix="/productos", tags=["Productos"])


@productos_router.get("/", response_model=StandardResponse)
def listar_productos(db: Session = Depends(get_db)):
    data = service.listar_productos(db)
    return ok(data=[ProductoOut.model_validate(p) for p in data],
              message=f"{len(data)} producto(s) encontrado(s)")


@productos_router.get("/{producto_id}", response_model=StandardResponse)
def obtener_producto(producto_id: int, db: Session = Depends(get_db)):
    producto = service.obtener_producto(db, producto_id)
    if producto is None:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return ok(data=ProductoOut.model_validate(producto))


@productos_router.post("/", response_model=StandardResponse, status_code=status.HTTP_201_CREATED)
def crear_producto(data: ProductoCreate, db: Session = Depends(get_db)):
    nuevo = service.crear_producto(db, data)
    return created(data=ProductoOut.model_validate(nuevo),
                   message="Producto creado exitosamente")


@productos_router.put("/{producto_id}", response_model=StandardResponse)
def actualizar_producto(producto_id: int, data: ProductoUpdate,
                        db: Session = Depends(get_db)):
    producto = service.actualizar_producto(db, producto_id, data)
    if producto is None:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return ok(data=ProductoOut.model_validate(producto),
              message="Producto actualizado exitosamente")


@productos_router.delete("/{producto_id}", response_model=StandardResponse)
def eliminar_producto(producto_id: int, db: Session = Depends(get_db)):
    ok_ = service.eliminar_producto(db, producto_id)
    if not ok_:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return deleted(message="Producto eliminado exitosamente")


# ── ProductoCategoria ─────────────────────────────────────────────────────────
pc_router = APIRouter(prefix="/producto-categoria", tags=["ProductoCategoria"])


@pc_router.get("/", response_model=StandardResponse)
def listar_asociaciones(db: Session = Depends(get_db)):
    data = service.listar_asociaciones(db)
    return ok(data=[ProductoCategoriaOut.model_validate(a) for a in data])


@pc_router.post("/", response_model=StandardResponse, status_code=status.HTTP_201_CREATED)
def crear_asociacion(data: ProductoCategoriaCreate, db: Session = Depends(get_db)):
    asoc = service.crear_asociacion(db, data)
    if asoc is None:
        raise HTTPException(status_code=400, detail="La asociación ya existe")
    return created(data=ProductoCategoriaOut.model_validate(asoc),
                   message="Asociación producto-categoría creada")


@pc_router.delete("/{producto_id}/{categoria_id}", response_model=StandardResponse)
def eliminar_asociacion(producto_id: int, categoria_id: int,
                        db: Session = Depends(get_db)):
    ok_ = service.eliminar_asociacion(db, producto_id, categoria_id)
    if not ok_:
        raise HTTPException(status_code=404, detail="Asociación no encontrada")
    return deleted(message="Asociación eliminada exitosamente")


# ── ProductoIngrediente ───────────────────────────────────────────────────────
pi_router = APIRouter(prefix="/producto-ingrediente", tags=["ProductoIngrediente"])


@pi_router.get("/{producto_id}", response_model=StandardResponse)
def listar_ingredientes(producto_id: int, db: Session = Depends(get_db)):
    data = service.listar_ingredientes_producto(db, producto_id)
    return ok(data=[ProductoIngredienteOut.model_validate(i) for i in data])


@pi_router.post("/", response_model=StandardResponse, status_code=status.HTTP_201_CREATED)
def agregar_ingrediente(data: ProductoIngredienteCreate, db: Session = Depends(get_db)):
    pi = service.crear_ingrediente_producto(db, data)
    if pi is None:
        raise HTTPException(status_code=400, detail="El ingrediente ya está asociado")
    return created(data=ProductoIngredienteOut.model_validate(pi),
                   message="Ingrediente asociado al producto")


@pi_router.delete("/{producto_id}/{ingrediente_id}", response_model=StandardResponse)
def quitar_ingrediente(producto_id: int, ingrediente_id: int,
                       db: Session = Depends(get_db)):
    ok_ = service.eliminar_ingrediente_producto(db, producto_id, ingrediente_id)
    if not ok_:
        raise HTTPException(status_code=404, detail="Asociación no encontrada")
    return deleted(message="Ingrediente desvinculado del producto")


# Router principal del módulo
router.include_router(productos_router)
router.include_router(pc_router)
router.include_router(pi_router)
