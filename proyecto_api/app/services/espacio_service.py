import logging
from datetime import datetime, timezone
from fastapi import HTTPException, status
from bson import ObjectId
from bson.errors import InvalidId
from typing import List
from app.database import get_database
from app.models.espacio_model import EspacioModel
from app.schemas.espacio_schema import EspacioCreate, EspacioUpdate
from app.utils.bson import serialize_document, serialize_documents

logger = logging.getLogger(__name__)


async def crear_espacio(data: EspacioCreate) -> dict:
    db = get_database()
    modelo = EspacioModel(**data.model_dump())
    doc = modelo.to_mongo(exclude_id=True)
    resultado = await db.espacios.insert_one(doc)
    creado = await db.espacios.find_one({"_id": resultado.inserted_id})
    return serialize_document(creado)


async def obtener_todos_espacios() -> List[dict]:
    db = get_database()
    cursor = db.espacios.find().sort("nombre", 1)
    docs = await cursor.to_list(length=None)
    return serialize_documents(docs)


async def obtener_espacio_por_id(espacio_id: str) -> dict:
    db = get_database()
    try:
        object_id = ObjectId(espacio_id)
    except InvalidId:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="ID de espacio inválido")
    doc = await db.espacios.find_one({"_id": object_id})
    if not doc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Espacio no encontrado")
    return serialize_document(doc)


async def actualizar_espacio(espacio_id: str, data: EspacioUpdate) -> dict:
    db = get_database()
    try:
        object_id = ObjectId(espacio_id)
    except InvalidId:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="ID de espacio inválido")
    existente = await db.espacios.find_one({"_id": object_id})
    if not existente:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Espacio no encontrado")
    cambios = {k: v for k, v in data.model_dump(exclude_none=True).items()}
    if not cambios:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="No hay campos para actualizar")
    cambios["actualizado_en"] = datetime.now(timezone.utc)
    await db.espacios.update_one({"_id": object_id}, {"$set": cambios})
    actualizado = await db.espacios.find_one({"_id": object_id})
    return serialize_document(actualizado)


async def eliminar_espacio(espacio_id: str) -> dict:
    db = get_database()
    try:
        object_id = ObjectId(espacio_id)
    except InvalidId:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="ID de espacio inválido")
    doc = await db.espacios.find_one({"_id": object_id})
    if not doc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Espacio no encontrado")
    await db.espacios.delete_one({"_id": object_id})
    return {"mensaje": "Espacio eliminado correctamente", "id": espacio_id}


async def obtener_espacios_disponibles() -> List[dict]:
    db = get_database()
    cursor = db.espacios.find({"disponible": True}).sort("nombre", 1)
    docs = await cursor.to_list(length=None)
    return serialize_documents(docs)
