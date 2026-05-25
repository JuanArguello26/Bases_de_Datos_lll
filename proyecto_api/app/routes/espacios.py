from fastapi import APIRouter, status
from typing import List
from app.schemas.espacio_schema import EspacioCreate, EspacioUpdate, EspacioResponse
from app.services import espacio_service

router = APIRouter(prefix="/espacios", tags=["Espacios"])


@router.post(
    "/",
    response_model=EspacioResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Crear espacio",
    description="Registra un nuevo espacio disponible para reservas en el sistema.",
    responses={
        201: {"description": "Espacio creado exitosamente"},
        400: {"description": "Datos inválidos"},
    },
)
async def crear_espacio(data: EspacioCreate):
    return await espacio_service.crear_espacio(data)


@router.get(
    "/",
    response_model=List[EspacioResponse],
    summary="Listar espacios",
    description="Obtiene todos los espacios registrados ordenados alfabéticamente por nombre.",
)
async def listar_espacios():
    return await espacio_service.obtener_todos_espacios()


@router.get(
    "/disponibles",
    response_model=List[EspacioResponse],
    summary="Espacios disponibles",
    description="Obtiene únicamente los espacios que están marcados como disponibles para reservar.",
)
async def espacios_disponibles():
    return await espacio_service.obtener_espacios_disponibles()


@router.get(
    "/{espacio_id}",
    response_model=EspacioResponse,
    summary="Obtener espacio por ID",
    description="Retorna los datos de un espacio específico mediante su identificador único.",
    responses={
        200: {"description": "Espacio encontrado"},
        400: {"description": "ID inválido"},
        404: {"description": "Espacio no encontrado"},
    },
)
async def obtener_espacio(espacio_id: str):
    return await espacio_service.obtener_espacio_por_id(espacio_id)


@router.put(
    "/{espacio_id}",
    response_model=EspacioResponse,
    summary="Actualizar espacio",
    description="Actualiza parcial o totalmente los datos de un espacio existente.",
    responses={
        200: {"description": "Espacio actualizado correctamente"},
        400: {"description": "ID inválido o sin campos para actualizar"},
        404: {"description": "Espacio no encontrado"},
    },
)
async def actualizar_espacio(espacio_id: str, data: EspacioUpdate):
    return await espacio_service.actualizar_espacio(espacio_id, data)


@router.delete(
    "/{espacio_id}",
    status_code=status.HTTP_200_OK,
    summary="Eliminar espacio",
    description="Elimina un espacio del sistema de forma permanente.",
    responses={
        200: {"description": "Espacio eliminado correctamente"},
        400: {"description": "ID inválido"},
        404: {"description": "Espacio no encontrado"},
    },
)
async def eliminar_espacio(espacio_id: str):
    return await espacio_service.eliminar_espacio(espacio_id)
