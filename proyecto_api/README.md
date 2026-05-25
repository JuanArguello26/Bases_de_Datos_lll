# Sistema de Reservas de Espacios

API REST para la gestión eficiente de reservas de espacios universitarios. Desarrollada con FastAPI y MongoDB, permite a estudiantes y docentes consultar disponibilidad, realizar reservas y administrar espacios de forma ágil y centralizada.

---

## Problema que Resuelve

En las universidades, la gestión de aulas, laboratorios y salones suele realizarse mediante hojas de cálculo, formularios físicos o sistemas descentralizados, lo que genera:

- **Conflictos de horarios** por reservas duplicadas.
- **Pérdida de información** al no contar con persistencia centralizada.
- **Dificultad para consultar disponibilidad** en tiempo real.
- **Nula escalabilidad** ante el crecimiento de la comunidad universitaria.

Este sistema centraliza y automatiza el proceso mediante una API REST moderna, documentada y preparada para producción.

---

## Tecnologías Usadas

| Tecnología | Versión | Propósito |
|---|---|---|
| [FastAPI](https://fastapi.tiangolo.com/) | 0.115+ | Framework web asíncrono de alto rendimiento |
| [MongoDB](https://www.mongodb.com/) | 7.0+ | Base de datos NoSQL orientada a documentos |
| [Motor](https://motor.readthedocs.io/) | 3.6+ | Driver asíncrono oficial de MongoDB para Python |
| [Pydantic](https://docs.pydantic.dev/) | 2.10+ | Validación de datos y serialización |
| [Pydantic Settings](https://docs.pydantic.dev/latest/concepts/pydantic_settings/) | 2.7+ | Gestión de configuración con variables de entorno |
| [Uvicorn](https://www.uvicorn.org/) | 0.34+ | Servidor ASGI de alto rendimiento |
| [Python-dotenv](https://github.com/theskumar/python-dotenv) | 1.0+ | Carga de archivos `.env` |

---

## Arquitectura

Se implementó una **arquitectura en capas** (Layered Architecture) que separa responsabilidades en cuatro niveles:

```
┌─────────────────────────────────────────┐
│              ROUTES (API)               │  ← Capa de presentación (HTTP)
├─────────────────────────────────────────┤
│            SERVICES (Lógica)            │  ← Capa de negocio
├─────────────────────────────────────────┤
│        MODELS / SCHEMAS (Datos)         │  ← Capa de dominio
├─────────────────────────────────────────┤
│            DATABASE (Persistencia)      │  ← Capa de infraestructura
└─────────────────────────────────────────┘
```

**Flujo de una petición:**

1. El cliente envía una solicitud HTTP a un endpoint.
2. El **router** valida el esquema de entrada con Pydantic.
3. El **service** ejecuta la lógica de negocio (validaciones, reglas).
4. El **model** se serializa/deserializa para interactuar con MongoDB.
5. La respuesta viaja de vuelta a través de las mismas capas.

---

## Estructura del Proyecto

```
proyecto_api/
│
├── app/
│   ├── __init__.py
│   ├── main.py                  # Punto de entrada, configuración FastAPI
│   ├── database.py              # Conexión asíncrona con MongoDB (Motor)
│   │
│   ├── core/
│   │   ├── __init__.py
│   │   └── config.py            # Configuración vía pydantic-settings
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   ├── usuario_model.py      # Modelo de usuario con serialización MongoDB
│   │   ├── espacio_model.py      # Modelo de espacio
│   │   └── reserva_model.py      # Modelo de reserva
│   │
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── usuario_schema.py     # Schemas Pydantic (Create, Update, Response)
│   │   ├── espacio_schema.py
│   │   └── reserva_schema.py     # Incluye Enum EstadoReserva
│   │
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── usuarios.py           # CRUD de usuarios
│   │   ├── espacios.py           # CRUD + consulta espacios disponibles
│   │   └── reservas.py           # CRUD + consultas activas y por fecha
│   │
│   ├── services/
│   │   ├── __init__.py
│   │   ├── usuario_service.py    # Lógica de negocio para usuarios
│   │   ├── espacio_service.py    # Lógica de negocio para espacios
│   │   └── reserva_service.py    # Lógica de negocio para reservas
│   │
│   └── utils/
│       ├── __init__.py
│       └── bson.py               # Serialización ObjectId, helpers MongoDB ↔ JSON
│
├── .env                          # Variables de entorno (local, no se comparte)
├── .env.example                  # Plantilla de configuración
├── requirements.txt              # Dependencias del proyecto
├── README.md                     # Documentación
└── seed_data.py                  # Población inicial de la base de datos
```

---

## Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/tu-usuario/sistema-reservas-espacios.git
cd sistema-reservas-espacios
```

### 2. Crear entorno virtual

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Configurar variables de entorno

```bash
cp .env.example .env
```

Editar `.env` si es necesario:

```env
MONGO_URI=mongodb://localhost:27017
MONGO_DATABASE=reservas_espacios
MONGO_MAX_POOL_SIZE=10
MONGO_CONNECTION_TIMEOUT_MS=5000
SERVER_HOST=0.0.0.0
SERVER_PORT=8000
DEBUG=True
```

### 5. Iniciar MongoDB

Asegúrate de tener MongoDB corriendo localmente:

```bash
mongod --dbpath /data/db
```

O usando Docker:

```bash
docker run -d -p 27017:27017 --name mongo mongo:7
```

---

## Ejecución

### Iniciar servidor

```bash
uvicorn app.main:app --reload
```

El servidor se iniciará en `http://localhost:8000`.

### Poblar base de datos con datos de prueba

```bash
python seed_data.py
```

Esto insertará **6 usuarios**, **6 espacios** y **12 reservas** realistas para pruebas.

---

## Endpoints

### Usuarios

| Método | Ruta | Descripción | Códigos |
|---|---|---|---|
| `POST` | `/api/v1/usuarios/` | Crear un nuevo usuario | `201` |
| `GET` | `/api/v1/usuarios/` | Listar todos los usuarios | `200` |
| `GET` | `/api/v1/usuarios/{id}` | Obtener usuario por ID | `200`, `400`, `404` |
| `PUT` | `/api/v1/usuarios/{id}` | Actualizar usuario | `200`, `400`, `404` |
| `DELETE` | `/api/v1/usuarios/{id}` | Eliminar usuario | `200`, `400`, `404` |

### Espacios

| Método | Ruta | Descripción | Códigos |
|---|---|---|---|
| `POST` | `/api/v1/espacios/` | Crear un nuevo espacio | `201` |
| `GET` | `/api/v1/espacios/` | Listar todos los espacios | `200` |
| `GET` | `/api/v1/espacios/disponibles` | Listar solo espacios disponibles | `200` |
| `GET` | `/api/v1/espacios/{id}` | Obtener espacio por ID | `200`, `400`, `404` |
| `PUT` | `/api/v1/espacios/{id}` | Actualizar espacio | `200`, `400`, `404` |
| `DELETE` | `/api/v1/espacios/{id}` | Eliminar espacio | `200`, `400`, `404` |

### Reservas

| Método | Ruta | Descripción | Códigos |
|---|---|---|---|
| `POST` | `/api/v1/reservas/` | Crear una nueva reserva | `201` |
| `GET` | `/api/v1/reservas/` | Listar todas las reservas | `200` |
| `GET` | `/api/v1/reservas/activas` | Listar reservas con estado `activa` | `200` |
| `GET` | `/api/v1/reservas/buscar?fecha=YYYY-MM-DD` | Buscar reservas por fecha | `200`, `400` |
| `GET` | `/api/v1/reservas/{id}` | Obtener reserva por ID | `200`, `400`, `404` |
| `PUT` | `/api/v1/reservas/{id}` | Actualizar reserva | `200`, `400`, `404` |
| `DELETE` | `/api/v1/reservas/{id}` | Eliminar reserva | `200`, `400`, `404` |

---

## Ejemplos Request / Response

### Crear usuario

```http
POST /api/v1/usuarios/
Content-Type: application/json

{
    "nombre": "Juan Pérez",
    "correo": "juan.perez@universidad.edu",
    "telefono": "+52 55 1234 5678"
}
```

```json
// 201 Created
{
    "_id": "664a1b2c3d4e5f6a7b8c9d0e",
    "nombre": "Juan Pérez",
    "correo": "juan.perez@universidad.edu",
    "telefono": "+52 55 1234 5678",
    "creado_en": "2026-05-25T12:00:00",
    "actualizado_en": "2026-05-25T12:00:00"
}
```

### Crear reserva

```http
POST /api/v1/reservas/
Content-Type: application/json

{
    "usuario_id": "664a1b2c3d4e5f6a7b8c9d0e",
    "espacio_id": "664a1b2c3d4e5f6a7b8c9d0f",
    "fecha": "2026-06-01",
    "hora_inicio": "08:00:00",
    "hora_fin": "10:00:00",
    "estado": "activa"
}
```

```json
// 201 Created
{
    "_id": "664a1b2c3d4e5f6a7b8c9d10",
    "usuario_id": "664a1b2c3d4e5f6a7b8c9d0e",
    "espacio_id": "664a1b2c3d4e5f6a7b8c9d0f",
    "fecha": "2026-06-01",
    "hora_inicio": "08:00:00",
    "hora_fin": "10:00:00",
    "estado": "activa",
    "creado_en": "2026-05-25T12:00:00",
    "actualizado_en": "2026-05-25T12:00:00"
}
```

### Buscar reservas por fecha

```http
GET /api/v1/reservas/buscar?fecha=2026-06-01
```

```json
// 200 OK
[
    {
        "_id": "664a...",
        "usuario_id": "664a...",
        "espacio_id": "664a...",
        "fecha": "2026-06-01",
        "hora_inicio": "08:00:00",
        "hora_fin": "10:00:00",
        "estado": "activa",
        "creado_en": "2026-05-25T12:00:00",
        "actualizado_en": "2026-05-25T12:00:00"
    }
]
```

### Espacios disponibles

```http
GET /api/v1/espacios/disponibles
```

```json
// 200 OK
[
    {
        "_id": "664a...",
        "nombre": "Aula Magna B-203",
        "capacidad": 80,
        "ubicacion": "Edificio B, segundo piso",
        "disponible": true,
        "creado_en": "2026-05-25T12:00:00",
        "actualizado_en": "2026-05-25T12:00:00"
    }
]
```

### Error (ID inválido)

```http
GET /api/v1/usuarios/id-invalido
```

```json
// 400 Bad Request
{
    "detail": "ID de usuario inválido"
}
```

### Error (no encontrado)

```http
GET /api/v1/usuarios/664a1b2c3d4e5f6a7b8c9999
```

```json
// 404 Not Found
{
    "detail": "Usuario no encontrado"
}
```

---

## MongoDB Explicado

### ¿Por qué MongoDB?

| Aspecto | Beneficio |
|---|---|
| **Documentos flexibles** | Cada reserva puede tener campos distintos sin migraciones rígidas. |
| **Esquema dinámico** | Ideal para prototipado universitario donde los requisitos cambian rápido. |
| **Consultas embedidas** | Se pueden anidar datos relacionados (ej. historial de cambios dentro de la reserva). |
| **Escalabilidad horizontal** | Sharding nativo para cuando la universidad crezca. |
| **Motor asíncrono** | `Motor` permite operaciones no bloqueantes, maximizando el rendimiento de FastAPI. |

### Colecciones utilizadas

| Colección | Documento tipo | Propósito |
|---|---|---|
| `usuarios` | `UsuarioModel` | Almacena datos de estudiantes, docentes y administradores. |
| `espacios` | `EspacioModel` | Catálogo de aulas, laboratorios, auditorios, etc. |
| `reservas` | `ReservaModel` | Registro de reservas vinculadas a usuarios y espacios. |

### Serialización ObjectId

MongoDB usa `ObjectId` como identificador por defecto, pero JSON no lo soporta. La capa `utils/bson.py` resuelve esto con:

```python
def serialize_document(doc: dict) -> dict:
    # Convierte ObjectId → str, datetime → isoformat
    # Renombra _id → id para cumplir con JSON convencional
```

---

## Consultas Adicionales Implementadas

### 1. `GET /reservas/activas`

Filtra reservas cuyo estado sea `"activa"` y las ordena por fecha y hora ascendente. Útil para mostrar en un dashboard las reservas vigentes del día.

```python
db.reservas.find({"estado": "activa"}).sort("fecha", 1).sort("hora_inicio", 1)
```

### 2. `GET /reservas/buscar?fecha=YYYY-MM-DD`

Permite consultar todas las reservas de una fecha específica. El parámetro `fecha` se valida automáticamente como `date` gracias a Pydantic.

```python
db.reservas.find({"fecha": fecha.isoformat()}).sort("hora_inicio", 1)
```

### 3. `GET /espacios/disponibles`

Retorna únicamente los espacios marcados como `disponible: true`, ordenados alfabéticamente. Permite a los usuarios ver rápidamente qué espacios están libres para reservar.

```python
db.espacios.find({"disponible": True}).sort("nombre", 1)
```

---

## Documentación Interactiva (Swagger)

Una vez el servidor esté corriendo, la documentación interactiva está disponible en:

| Herramienta | URL |
|---|---|
| **Swagger UI** | [http://localhost:8000/docs](http://localhost:8000/docs) |
| **ReDoc** | [http://localhost:8000/redoc](http://localhost:8000/redoc) |

> *Nota: Agregar captura de pantalla de `/docs` aquí durante la sustentación.*

![Swagger UI Preview](https://via.placeholder.com/800x400?text=Swagger+UI+Screenshot)

Swagger permite:
- Probar cada endpoint directamente desde el navegador.
- Ver esquemas de solicitud y respuesta.
- Visualizar códigos de estado HTTP documentados.
- Explorar ejemplos de cada campo.

---

## Mejora Futura: Redis

Para optimizar el rendimiento en producción, se propone integrar **Redis** como caché:

| Problema actual | Solución con Redis |
|---|---|
| Cada consulta de disponibilidad lee MongoDB | Cachear `espacios_disponibles` con TTL de 30 segundos. |
| Buscar reservas activas repetidamente | Almacenar resultado en Redis y refrescar con cada creación/cancelación. |
| Múltiples lecturas del mismo documento | Usar `redis-py` con patrón Cache-Aside. |

```python
# Pseudocódigo de implementación futura
async def obtener_espacios_disponibles():
    cache = await redis.get("espacios:disponibles")
    if cache:
        return json.loads(cache)
    data = await servicio.obtener_espacios_disponibles()
    await redis.setex("espacios:disponibles", 30, json.dumps(data))
    return data
```

---

## Explicación Técnica para Sustentación

### ¿Por qué FastAPI?

- **Rendimiento superior**: Benchmarks comparables a Node.js y Go.
- **Tipado estático**: Detecta errores en tiempo de desarrollo.
- **Documentación automática**: OpenAPI se genera desde el código.
- **Asincronía nativa**: `async/await` sin configuración adicional.

### Manejo de errores

Cada capa maneja sus excepciones:
1. **Schemas**: Validación Pydantic (422 si los datos no cumplen el schema).
2. **Services**: `HTTPException` con código semántico (400, 404).
3. **Routes**: Capturan y devuelven la respuesta al cliente.

### Seguridad de datos

- `ObjectId` se serializa siempre a `str` en las respuestas.
- No se exponen errores internos de MongoDB al cliente.
- Las variables sensibles viajan en `.env`, ignorado por Git.

### Escalabilidad

- **Horizontal**: MongoDB replica sets + balanceador de carga.
- **Vertical**: Uvicorn con workers múltiples: `uvicorn app.main:app --workers 4`.
- **Caché**: Redis reduce la carga en lecturas frecuentes.

---

## Licencia

Proyecto académico sin fines comerciales. Universidad — Sistema de Reservas de Espacios.
