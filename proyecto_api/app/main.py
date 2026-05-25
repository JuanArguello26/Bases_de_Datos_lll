import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.database import connect_to_mongo, close_mongo_connection, ping_database
from app.routes.reservas import router as reservas_router
from app.routes.usuarios import router as usuarios_router
from app.routes.espacios import router as espacios_router

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

tags_metadata = [
    {"name": "Reservas", "description": "Operaciones sobre reservas de espacios"},
    {"name": "Usuarios", "description": "Operaciones sobre usuarios del sistema"},
    {"name": "Espacios", "description": "Operaciones sobre espacios disponibles"},
    {"name": "Health", "description": "Endpoints de monitoreo y salud del sistema"},
]


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Starting up %s", settings.PROJECT_NAME)
    try:
        await connect_to_mongo()
        logger.info("MongoDB connection established")
    except Exception as e:
        logger.warning("MongoDB not available at startup: %s", e)
    yield
    logger.info("Shutting down %s", settings.PROJECT_NAME)
    await close_mongo_connection()


app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.PROJECT_VERSION,
    description=settings.PROJECT_DESCRIPTION,
    openapi_tags=tags_metadata,
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc",
)

# Orígenes permitidos para el frontend en desarrollo y producción
CORS_ORIGINS = [
    "http://localhost:5500",      # Live Server (VS Code)
    "http://localhost:3000",      # React / Next.js
    "http://localhost:5173",      # Vite
    "http://localhost:8080",      # Vue / otros
    "http://localhost:8000",      # Mismo servidor (vista previa)
    "http://127.0.0.1:5500",      # Live Server por IP
    "http://127.0.0.1:3000",      # React por IP
    "http://127.0.0.1:5173",      # Vite por IP
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS", "PATCH"],
    allow_headers=[
        "Content-Type",
        "Authorization",
        "Accept",
        "Origin",
        "X-Requested-With",
    ],
)

app.include_router(reservas_router, prefix=settings.API_V1_PREFIX)
app.include_router(usuarios_router, prefix=settings.API_V1_PREFIX)
app.include_router(espacios_router, prefix=settings.API_V1_PREFIX)


@app.get("/", tags=["Health"])
async def root():
    return {
        "name": settings.PROJECT_NAME,
        "version": settings.PROJECT_VERSION,
        "status": "running",
    }


@app.get("/health", tags=["Health"])
async def health():
    db_ok = await ping_database()
    return {
        "status": "healthy" if db_ok else "unhealthy",
        "database": "connected" if db_ok else "disconnected",
        "version": settings.PROJECT_VERSION,
    }
