# Backend - TP4 Programación IV (TUPaD)

API REST construida con **FastAPI + SQLAlchemy + PostgreSQL**.  
Extiende el TP3 con nuevos modelos, campos de auditoría, soft delete y respuestas estandarizadas.

## Novedades respecto al TP3

| Mejora | Detalle |
|---|---|
| Auditoría | `created_at`, `updated_at`, `deleted_at` en todos los modelos |
| Soft delete | `DELETE` no borra el registro, setea `deleted_at` |
| Respuestas estandarizadas | Todos los endpoints devuelven `{ success, message, data }` |
| `Categoria.parent_id` | Auto-referencia para categorías jerárquicas |
| `Categoria.imagen_url` | Nueva columna |
| `Producto.stock_cantidad` | Control de stock |
| `Producto.imagenes_url` | Array nativo PostgreSQL |
| `Producto.precio_base` | Tipo `DECIMAL(10,2)` correcto |
| `ProductoCategoria.es_principal` | Indica si es la categoría principal |
| Nuevo módulo `Ingrediente` | CRUD completo |
| Nueva tabla `ProductoIngrediente` | Relación con campo `es_removible` |

## Requisitos

- Python 3.10+
- PostgreSQL 13+

## Configuración de la base de datos

```sql
CREATE DATABASE fastapi_productos_v2;
```

Editá el archivo `.env` con tu usuario y contraseña:

```
DATABASE_URL=postgresql://TU_USUARIO:TU_CONTRASEÑA@localhost:5432/fastapi_productos_v2
```

## Instalación

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows
source .venv/bin/activate     # Linux/Mac
pip install -r requirements.txt
```

## Ejecutar

```bash
fastapi dev app/main.py
```

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Estructura

```
fastapi-productos-v2/
├── app/
│   ├── main.py
│   ├── core/
│   │   ├── database.py       # Engine + get_db
│   │   └── response.py       # Respuestas estandarizadas
│   ├── categoria/            # CRUD Categoría (con parent_id, soft delete)
│   ├── ingrediente/          # CRUD Ingrediente (NUEVO)
│   └── producto/             # CRUD Producto + ProductoCategoria + ProductoIngrediente
├── .env
├── requests.http             # REST Client
└── requirements.txt
```

## Endpoints

### Categorías
| Método | Ruta | Descripción |
|---|---|---|
| GET | `/categorias/` | Listar activas |
| GET | `/categorias/{id}` | Obtener por id |
| POST | `/categorias/` | Crear |
| PUT | `/categorias/{id}` | Actualizar |
| DELETE | `/categorias/{id}` | Soft delete |

### Ingredientes
| Método | Ruta | Descripción |
|---|---|---|
| GET | `/ingredientes/` | Listar |
| GET | `/ingredientes/{id}` | Obtener |
| POST | `/ingredientes/` | Crear |
| PUT | `/ingredientes/{id}` | Actualizar |
| DELETE | `/ingredientes/{id}` | Eliminar |

### Productos
| Método | Ruta | Descripción |
|---|---|---|
| GET | `/productos/` | Listar activos |
| GET | `/productos/{id}` | Obtener |
| POST | `/productos/` | Crear |
| PUT | `/productos/{id}` | Actualizar |
| DELETE | `/productos/{id}` | Soft delete |

### ProductoCategoria
| Método | Ruta | Descripción |
|---|---|---|
| GET | `/producto-categoria/` | Listar |
| POST | `/producto-categoria/` | Asociar |
| DELETE | `/producto-categoria/{p_id}/{c_id}` | Desasociar |

### ProductoIngrediente
| Método | Ruta | Descripción |
|---|---|---|
| GET | `/producto-ingrediente/{producto_id}` | Ingredientes de un producto |
| POST | `/producto-ingrediente/` | Agregar ingrediente |
| DELETE | `/producto-ingrediente/{p_id}/{i_id}` | Quitar ingrediente |

## Formato de respuesta estandarizada

Todos los endpoints devuelven:

```json
{
  "success": true,
  "message": "2 producto(s) encontrado(s)",
  "data": [...]
}
```

## REST Client

Abrí `requests.http` en VS Code con la extensión **REST Client** y usá **Send Request** en cada bloque.
