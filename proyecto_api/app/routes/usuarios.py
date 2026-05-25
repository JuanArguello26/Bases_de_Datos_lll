from fastapi import APIRouter, status
from typing import List
from app.schemas.usuario_schema import UsuarioCreate, UsuarioUpdate, UsuarioResponse
from app.services import usuario_service

router = APIRouter(prefix="/usuarios", tags=["Usuarios"])


@router.post(
    "/",
    response_model=UsuarioResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Crear usuario",
    description="Registra un nuevo usuario en el sistema con los datos proporcionados.",
    responses={
        201: {"description": "Usuario creado exitosamente"},
        400: {"description": "Datos inválidos (email duplicado o validación fallida)"},
    },
)
async def crear_usuario(data: UsuarioCreate):
    return await usuario_service.crear_usuario(data)


@router.get(
    "/",
    response_model=List[UsuarioResponse],
    summary="Listar usuarios",
    description="Obtiene todos los usuarios registrados ordenados por fecha de creación descendente.",
)
async def listar_usuarios():
    return await usuario_service.obtener_todos_usuarios()


@router.get(
    "/{usuario_id}",
    response_model=UsuarioResponse,
    summary="Obtener usuario por ID",
    description="Retorna los datos de un usuario específico mediante su identificador único.",
    responses={
        200: {"description": "Usuario encontrado"},
        400: {"description": "ID inválido"},
        404: {"description": "Usuario no encontrado"},
    },
)
async def obtener_usuario(usuario_id: str):
    return await usuario_service.obtener_usuario_por_id(usuario_id)


@router.put(
    "/{usuario_id}",
    response_model=UsuarioResponse,
    summary="Actualizar usuario",
    description="Actualiza parcial o totalmente los datos de un usuario existente.",
    responses={
        200: {"description": "Usuario actualizado correctamente"},
        400: {"description": "ID inválido o sin campos para actualizar"},
        404: {"description": "Usuario no encontrado"},
    },
)
async def actualizar_usuario(usuario_id: str, data: UsuarioUpdate):
    return await usuario_service.actualizar_usuario(usuario_id, data)


@router.delete(
    "/{usuario_id}",
    status_code=status.HTTP_200_OK,
    summary="Eliminar usuario",
    description="Elimina un usuario del sistema de forma permanente.",
    responses={
        200: {"description": "Usuario eliminado correctamente"},
        400: {"description": "ID inválido"},
        404: {"description": "Usuario no encontrado"},
    },
)
async def eliminar_usuario(usuario_id: str):
    return await usuario_service.eliminar_usuario(usuario_id)
