# Sistema de Reservas de Espacios Universitarios

Aplicación web full-stack para la gestión de reservas de espacios universitarios. Backend con **FastAPI + MongoDB** y frontend vanilla **HTML/CSS/JS**.

---

## Arquitectura

```
┌──────────────────────────────────────────────────┐
│                   FRONTEND                       │
│           HTML + CSS + JS (vanilla)              │
│              fetch API → 5500                    │
├──────────────────────────────────────────────────┤
│                    API REST                      │
│          FastAPI + Uvicorn ← 8000                │
├──────────────────────────────────────────────────┤
│               CAPA DE NEGOCIO                    │
│        Services (CRUD + validaciones)            │
├──────────────────────────────────────────────────┤
│               BASE DE DATOS                      │
│       MongoDB (Motor asíncrono) ← 27017          │
└──────────────────────────────────────────────────┘
```

## Estructura del Proyecto

```
Bases_de_Datos_lll/
│
├── frontend/                     # Aplicación web (cliente)
│   ├── index.html                # Dashboard principal
│   ├── pages/
│   │   ├── reservas.html         # CRUD reservas
│   │   ├── usuarios.html         # CRUD usuarios
│   │   └── espacios.html         # CRUD espacios
│   ├── js/
│   │   ├── api.js                # Cliente HTTP (fetch wrapper)
│   │   ├── dashboard.js          # Lógica del dashboard
│   │   ├── reservas.js           # Lógica CRUD reservas
│   │   ├── usuarios.js           # Lógica CRUD usuarios
│   │   └── espacios.js           # Lógica CRUD espacios
│   └── css/
│       └── styles.css            # Estilos globales
│
├── proyecto_api/                 # API REST (servidor)
│   ├── app/
│   │   ├── main.py               # Punto de entrada FastAPI
│   │   ├── database.py           # Conexión MongoDB (Motor)
│   │   ├── core/config.py        # Configuración (.env)
│   │   ├── models/               # Modelos de datos
│   │   ├── schemas/              # Validación Pydantic
│   │   ├── routes/               # Endpoints CRUD
│   │   ├── services/             # Lógica de negocio
│   │   └── utils/bson.py         # Serialización ObjectId
│   ├── .env.example              # Plantilla de configuración
│   ├── requirements.txt          # Dependencias Python
│   ├── seed_data.py              # Datos de prueba
│   └── README.md                 # Documentación técnica detallada
│
├── .gitignore
└── README.md                     # Este archivo
```

## Requisitos

- Python 3.10+
- MongoDB 7.0+ (corriendo localmente)
- Navegador web moderno

## Instalación y Ejecución

### 1. Clonar

```bash
git clone https://github.com/JuanArguello26/Bases_de_Datos_lll.git
cd Bases_de_Datos_lll
```

### 2. Backend

```bash
cd proyecto_api
python -m venv venv
venv\Scripts\activate      # Windows
pip install -r requirements.txt
cp .env.example .env
```

Editar `.env` si es necesario (los valores por defecto funcionan para desarrollo local).

### 3. Iniciar MongoDB

Asegúrate de que MongoDB esté corriendo en `localhost:27017`.

**Con Docker:**
```bash
docker run -d -p 27017:27017 --name mongo mongo:7
```

### 4. Poblar la base de datos

```bash
cd proyecto_api
set PYTHONPATH=.
python seed_data.py
```

Esto inserta 6 usuarios, 6 espacios y 12 reservas de prueba.

### 5. Iniciar el servidor

```bash
cd proyecto_api
set PYTHONPATH=.
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

API disponible en `http://localhost:8000`
Swagger docs en `http://localhost:8000/docs`

### 6. Frontend

Abre el archivo `frontend/index.html` directamente en el navegador, o usa un servidor estático:

```bash
cd frontend
python -m http.server 5500
```

Luego abre `http://localhost:5500` en el navegador.

---

## Endpoints de la API

| Método | Ruta | Descripción |
|--------|------|-------------|
| `GET` | `/` | Mensaje de bienvenida |
| `GET` | `/health` | Estado del servidor |
| `POST` | `/api/v1/usuarios/` | Crear usuario |
| `GET` | `/api/v1/usuarios/` | Listar usuarios |
| `GET` | `/api/v1/usuarios/{id}` | Obtener usuario |
| `PUT` | `/api/v1/usuarios/{id}` | Actualizar usuario |
| `DELETE` | `/api/v1/usuarios/{id}` | Eliminar usuario |
| `POST` | `/api/v1/espacios/` | Crear espacio |
| `GET` | `/api/v1/espacios/` | Listar espacios |
| `GET` | `/api/v1/espacios/disponibles` | Espacios disponibles |
| `GET` | `/api/v1/espacios/{id}` | Obtener espacio |
| `PUT` | `/api/v1/espacios/{id}` | Actualizar espacio |
| `DELETE` | `/api/v1/espacios/{id}` | Eliminar espacio |
| `POST` | `/api/v1/reservas/` | Crear reserva |
| `GET` | `/api/v1/reservas/` | Listar reservas |
| `GET` | `/api/v1/reservas/activas` | Reservas activas |
| `GET` | `/api/v1/reservas/buscar?fecha=YYYY-MM-DD` | Reservas por fecha |
| `GET` | `/api/v1/reservas/{id}` | Obtener reserva |
| `PUT` | `/api/v1/reservas/{id}` | Actualizar reserva |
| `DELETE` | `/api/v1/reservas/{id}` | Eliminar reserva |

---

## Visualizar los Datos en MongoDB

Puedes ver los datos almacenados usando:

**MongoDB Compass** (GUI):
1. Abre Compass → New Connection → `mongodb://localhost:27017` → Connect
2. Selecciona la base de datos `reservas_espacios`
3. Explora las colecciones: `usuarios`, `espacios`, `reservas`

**mongosh** (terminal):
```bash
mongosh
use reservas_espacios
db.usuarios.find().pretty()
db.espacios.find().pretty()
db.reservas.find().pretty()
```

## Tecnologías

| Tecnología | Propósito |
|---|---|
| FastAPI | Framework web asíncrono |
| MongoDB | Base de datos NoSQL |
| Motor | Driver MongoDB asíncrono |
| Pydantic | Validación de datos |
| Uvicorn | Servidor ASGI |

## Licencia

Proyecto académico — Universidad.
