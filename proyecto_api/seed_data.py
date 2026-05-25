import asyncio
import logging
from datetime import date, time, datetime, timedelta, timezone
from app.database import connect_to_mongo, close_mongo_connection, get_database
from app.utils.bson import document_to_mongo

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

USUARIOS = [
    {"nombre": "Carlos Mendoza López", "correo": "carlos.mendoza@universidad.edu", "telefono": "+52 55 1234 5678"},
    {"nombre": "María Fernanda Ríos", "correo": "maria.rios@universidad.edu", "telefono": "+52 55 2345 6789"},
    {"nombre": "Diego Armando Solís", "correo": "diego.solis@universidad.edu", "telefono": "+52 55 3456 7890"},
    {"nombre": "Ana Lucía Torres", "correo": "ana.torres@universidad.edu", "telefono": "+52 55 4567 8901"},
    {"nombre": "Roberto Hernández Cruz", "correo": "roberto.hernandez@universidad.edu", "telefono": "+52 55 5678 9012"},
    {"nombre": "Laura Gabriela Peña", "correo": "laura.pena@universidad.edu", "telefono": "+52 55 6789 0123"},
]

ESPACIOS = [
    {"nombre": "Aula Magna B-203", "capacidad": 80, "ubicacion": "Edificio B, segundo piso", "disponible": True},
    {"nombre": "Sala de Cómputo C-105", "capacidad": 30, "ubicacion": "Edificio C, primer piso", "disponible": True},
    {"nombre": "Salón de Seminarios D-401", "capacidad": 25, "ubicacion": "Edificio D, cuarto piso", "disponible": True},
    {"nombre": "Auditorio Principal", "capacidad": 200, "ubicacion": "Edificio A, planta baja", "disponible": True},
    {"nombre": "Sala de Estudio E-302", "capacidad": 15, "ubicacion": "Edificio E, tercer piso", "disponible": True},
    {"nombre": "Laboratorio de Física F-101", "capacidad": 20, "ubicacion": "Edificio F, primer piso", "disponible": False},
]

BASE_FECHA = date(2026, 6, 1)
ESTADOS = ["activa", "activa", "activa", "finalizada", "cancelada"]


def generar_reservas(usuario_ids, espacio_ids):
    reservas = []
    hora = time(7, 0)

    for i in range(12):
        u_idx = i % len(usuario_ids)
        e_idx = i % len(espacio_ids)
        dia = i // 3
        h_inicio = time(7 + (i % 4) * 2, 0)
        h_fin = time(h_inicio.hour + 1, 30)
        if h_fin.hour >= 21:
            h_fin = time(20, 0)
        reservas.append({
            "usuario_id": usuario_ids[u_idx],
            "espacio_id": espacio_ids[e_idx],
            "fecha": (BASE_FECHA + timedelta(days=dia)).isoformat(),
            "hora_inicio": h_inicio.isoformat(),
            "hora_fin": h_fin.isoformat(),
            "estado": ESTADOS[i % len(ESTADOS)],
        })
    return reservas


async def seed():
    await connect_to_mongo()
    db = get_database()

    logger.info("Limpiando colecciones existentes...")
    await db.usuarios.drop()
    await db.espacios.drop()
    await db.reservas.drop()

    logger.info("Insertando %d usuarios...", len(USUARIOS))
    usuario_ids = []
    for u in USUARIOS:
        doc = document_to_mongo(u)
        doc["creado_en"] = datetime.now(timezone.utc)
        doc["actualizado_en"] = datetime.now(timezone.utc)
        result = await db.usuarios.insert_one(doc)
        usuario_ids.append(str(result.inserted_id))
        logger.info("  Usuario creado: %s (%s)", u["nombre"], u["correo"])

    logger.info("Insertando %d espacios...", len(ESPACIOS))
    espacio_ids = []
    for e in ESPACIOS:
        doc = document_to_mongo(e)
        doc["creado_en"] = datetime.now(timezone.utc)
        doc["actualizado_en"] = datetime.now(timezone.utc)
        result = await db.espacios.insert_one(doc)
        espacio_ids.append(str(result.inserted_id))
        logger.info("  Espacio creado: %s (cap. %d)", e["nombre"], e["capacidad"])

    reservas_data = generar_reservas(usuario_ids, espacio_ids)
    logger.info("Insertando %d reservas...", len(reservas_data))
    for r in reservas_data:
        doc = document_to_mongo(r)
        doc["creado_en"] = datetime.now(timezone.utc)
        doc["actualizado_en"] = datetime.now(timezone.utc)
        result = await db.reservas.insert_one(doc)
        logger.info("  Reserva creada: espacio=%s, fecha=%s, estado=%s",
                     r["espacio_id"][-6:], r["fecha"], r["estado"])

    await close_mongo_connection()
    logger.info("Seed completado exitosamente.")
    print(f"\nResumen: {len(USUARIOS)} usuarios, {len(ESPACIOS)} espacios, {len(reservas_data)} reservas insertadas.")


if __name__ == "__main__":
    asyncio.run(seed())
