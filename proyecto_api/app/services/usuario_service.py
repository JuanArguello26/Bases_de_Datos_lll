import logging
from datetime import datetime, timezone
from fastapi import HTTPException, status
from bson import ObjectId
from bson.errors import InvalidId
from typing import List
from app.database import get_database
from app.models.usuario_model import UsuarioModel
from app.schemas.usuario_schema import UsuarioCreate, UsuarioUpdate
from app.utils.bson import serialize_document, serialize_documents

logger = logging.getLogger(__name__)


async def crear_usuario(data: UsuarioCreate) -> dict:
    db = get_database()
    modelo = UsuarioModel(**data.model_dump())
    doc = modelo.to_mongo(exclude_id=True)
    resultado = await db.usuarios.insert_one(doc)
    creado = await db.usuarios.find_one({"_id": resultado.inserted_id})
    return serialize_document(creado)


async def obtener_todos_usuarios() -> List[dict]:
    db = get_database()
    cursor = db.usuarios.find().sort("creado_en", -1)
    docs = await cursor.to_list(length=None)
    return serialize_documents(docs)


async def obtener_usuario_por_id(usuario_id: str) -> dict:
    db = get_database()
    try:
        object_id = ObjectId(usuario_id)
    except InvalidId:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="ID de usuario inválido")
    doc = await db.usuarios.find_one({"_id": object_id})
    if not doc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Usuario no encontrado")
    return serialize_document(doc)


async def actualizar_usuario(usuario_id: str, data: UsuarioUpdate) -> dict:
    db = get_database()
    try:
        object_id = ObjectId(usuario_id)
    except InvalidId:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="ID de usuario inválido")
    existente = await db.usuarios.find_one({"_id": object_id})
    if not existente:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Usuario no encontrado")
    cambios = {k: v for k, v in data.model_dump(exclude_none=True).items()}
    if not cambios:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="No hay campos para actualizar")
    cambios["actualizado_en"] = datetime.now(timezone.utc)
    await db.usuarios.update_one({"_id": object_id}, {"$set": cambios})
    actualizado = await db.usuarios.find_one({"_id": object_id})
    return serialize_document(actualizado)


async def eliminar_usuario(usuario_id: str) -> dict:
    db = get_database()
    try:
        object_id = ObjectId(usuario_id)
    except InvalidId:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="ID de usuario inválido")
    doc = await db.usuarios.find_one({"_id": object_id})
    if not doc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Usuario no encontrado")
    await db.usuarios.delete_one({"_id": object_id})
    return {"mensaje": "Usuario eliminado correctamente", "id": usuario_id}
