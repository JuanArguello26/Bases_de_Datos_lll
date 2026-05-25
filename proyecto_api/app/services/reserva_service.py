import logging
from fastapi import HTTPException, status
from bson import ObjectId
from bson.errors import InvalidId
from typing import List
from datetime import date, datetime, timezone
from app.database import get_database
from app.models.reserva_model import ReservaModel
from app.schemas.reserva_schema import ReservaCreate, ReservaUpdate
from app.utils.bson import serialize_document, serialize_documents, document_to_mongo

logger = logging.getLogger(__name__)

COLECCION = "reservas"


async def crear_reserva(data: ReservaCreate) -> dict:
    db = get_database()
    modelo = ReservaModel(**data.model_dump())
    doc = modelo.to_mongo(exclude_id=True)
    resultado = await db[COLECCION].insert_one(doc)
    creado = await db[COLECCION].find_one({"_id": resultado.inserted_id})
    return serialize_document(creado)


async def obtener_todas_reservas() -> List[dict]:
    db = get_database()
    cursor = db[COLECCION].find().sort("fecha", -1).sort("hora_inicio", -1)
    docs = await cursor.to_list(length=None)
    return serialize_documents(docs)


async def obtener_reserva_por_id(reserva_id: str) -> dict:
    db = get_database()
    try:
        object_id = ObjectId(reserva_id)
    except InvalidId:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="ID de reserva inválido")
    doc = await db[COLECCION].find_one({"_id": object_id})
    if not doc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Reserva no encontrada")
    return serialize_document(doc)


async def actualizar_reserva(reserva_id: str, data: ReservaUpdate) -> dict:
    db = get_database()
    try:
        object_id = ObjectId(reserva_id)
    except InvalidId:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="ID de reserva inválido")
    existente = await db[COLECCION].find_one({"_id": object_id})
    if not existente:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Reserva no encontrada")
    cambios = {k: v for k, v in data.model_dump(exclude_none=True).items()}
    if not cambios:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="No hay campos para actualizar")
    cambios["actualizado_en"] = datetime.now(timezone.utc)
    cambios = document_to_mongo(cambios)
    await db[COLECCION].update_one({"_id": object_id}, {"$set": cambios})
    actualizado = await db[COLECCION].find_one({"_id": object_id})
    return serialize_document(actualizado)


async def eliminar_reserva(reserva_id: str) -> dict:
    db = get_database()
    try:
        object_id = ObjectId(reserva_id)
    except InvalidId:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="ID de reserva inválido")
    doc = await db[COLECCION].find_one({"_id": object_id})
    if not doc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Reserva no encontrada")
    await db[COLECCION].delete_one({"_id": object_id})
    return {"mensaje": "Reserva eliminada correctamente", "id": reserva_id}


async def obtener_reservas_activas() -> List[dict]:
    db = get_database()
    cursor = db[COLECCION].find({"estado": "activa"}).sort("fecha", 1).sort("hora_inicio", 1)
    docs = await cursor.to_list(length=None)
    return serialize_documents(docs)


async def obtener_reservas_por_fecha(fecha: date) -> List[dict]:
    db = get_database()
    cursor = db[COLECCION].find({"fecha": fecha.isoformat()}).sort("hora_inicio", 1)
    docs = await cursor.to_list(length=None)
    return serialize_documents(docs)
