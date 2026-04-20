"""Punto de entrada de la aplicación FastAPI - TP4."""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.database import Base, engine

# Importar modelos para que SQLAlchemy los registre antes de create_all
from app.categoria.model import Categoria          # noqa: F401
from app.ingrediente.model import Ingrediente      # noqa: F401
from app.producto.model import Producto, ProductoCategoria, ProductoIngrediente  # noqa: F401

from app.categoria.router import router as categoria_router
from app.ingrediente.router import router as ingrediente_router
from app.producto.router import router as producto_router

# Crear tablas automáticamente
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API Catálogo de Productos - TP4",
    description="Backend con modelos actualizados según diagrama TP4 - TUPaD",
    version="2.0.0",
)

# CORS para el frontend en Vite
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/", tags=["Root"])
def root():
    return {"message": "API Catálogo de Productos TP4 funcionando"}


app.include_router(categoria_router)
app.include_router(ingrediente_router)
app.include_router(producto_router)
