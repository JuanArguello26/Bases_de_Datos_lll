from fastapi import APIRouter, Query, status
from typing import List
from datetime import date
from app.schemas.reserva_schema import ReservaCreate, ReservaUpdate, ReservaResponse
from app.services import reserva_service

router = APIRouter(prefix="/reservas", tags=["Reservas"])


@router.post(
    "/",
    response_model=ReservaResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Crear reserva",
    description="Registra una nueva reserva de espacio en el sistema.",
    responses={
        201: {"description": "Reserva creada exitosamente"},
        400: {"description": "Datos inválidos o conflicto de horarios"},
    },
)
async def crear_reserva(data: ReservaCreate):
    return await reserva_service.crear_reserva(data)


@router.get(
    "/",
    response_model=List[ReservaResponse],
    summary="Listar reservas",
    description="Obtiene todas las reservas registradas ordenadas por fecha y hora descendente.",
)
async def listar_reservas():
    return await reserva_service.obtener_todas_reservas()


@router.get(
    "/activas",
    response_model=List[ReservaResponse],
    summary="Reservas activas",
    description="Obtiene todas las reservas con estado 'activa' ordenadas por fecha y hora ascendente.",
)
async def reservas_activas():
    return await reserva_service.obtener_reservas_activas()


@router.get(
    "/buscar",
    response_model=List[ReservaResponse],
    summary="Buscar reservas por fecha",
    description="Obtiene todas las reservas para una fecha específica en formato YYYY-MM-DD.",
    responses={400: {"description": "Formato de fecha inválido"}},
)
async def buscar_reservas(
    fecha: date = Query(..., description="Fecha de búsqueda (YYYY-MM-DD)", examples=["2026-06-01"]),
):
    return await reserva_service.obtener_reservas_por_fecha(fecha)


@router.get(
    "/{reserva_id}",
    response_model=ReservaResponse,
    summary="Obtener reserva por ID",
    description="Retorna los datos de una reserva específica mediante su identificador único.",
    responses={
        200: {"description": "Reserva encontrada"},
        400: {"description": "ID inválido"},
        404: {"description": "Reserva no encontrada"},
    },
)
async def obtener_reserva(reserva_id: str):
    return await reserva_service.obtener_reserva_por_id(reserva_id)


@router.put(
    "/{reserva_id}",
    response_model=ReservaResponse,
    summary="Actualizar reserva",
    description="Actualiza parcial o totalmente los datos de una reserva existente.",
    responses={
        200: {"description": "Reserva actualizada correctamente"},
        400: {"description": "ID inválido o sin campos para actualizar"},
        404: {"description": "Reserva no encontrada"},
    },
)
async def actualizar_reserva(reserva_id: str, data: ReservaUpdate):
    return await reserva_service.actualizar_reserva(reserva_id, data)


@router.delete(
    "/{reserva_id}",
    status_code=status.HTTP_200_OK,
    summary="Eliminar reserva",
    description="Elimina una reserva del sistema de forma permanente.",
    responses={
        200: {"description": "Reserva eliminada correctamente"},
        400: {"description": "ID inválido"},
        404: {"description": "Reserva no encontrada"},
    },
)
async def eliminar_reserva(reserva_id: str):
    return await reserva_service.eliminar_reserva(reserva_id)
