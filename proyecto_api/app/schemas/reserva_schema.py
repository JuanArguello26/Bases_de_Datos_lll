from pydantic import BaseModel, Field, field_validator
from datetime import date, time, datetime
from typing import Optional
from enum import Enum


class EstadoReserva(str, Enum):
    activa = "activa"
    cancelada = "cancelada"
    finalizada = "finalizada"


class ReservaBase(BaseModel):
    usuario_id: str = Field(
        ...,
        min_length=1,
        description="Identificador del usuario que realiza la reserva",
        examples=["664a1b2c3d4e5f6a7b8c9d0e"],
    )
    espacio_id: str = Field(
        ...,
        min_length=1,
        description="Identificador del espacio a reservar",
        examples=["664a1b2c3d4e5f6a7b8c9d0f"],
    )
    fecha: date = Field(
        ...,
        description="Fecha de la reserva",
        examples=["2026-06-01"],
    )
    hora_inicio: time = Field(
        ...,
        description="Hora de inicio de la reserva",
        examples=["08:00:00"],
    )
    hora_fin: time = Field(
        ...,
        description="Hora de fin de la reserva",
        examples=["10:00:00"],
    )
    estado: EstadoReserva = Field(
        default=EstadoReserva.activa,
        description="Estado actual de la reserva",
        examples=["activa"],
    )

    @field_validator("usuario_id", "espacio_id")
    @classmethod
    def id_no_vacio(cls, v: str) -> str:
        stripped = v.strip()
        if not stripped:
            raise ValueError("El ID no puede estar vacío")
        return stripped

    @field_validator("hora_fin")
    @classmethod
    def hora_fin_posterior(cls, v: time, info) -> time:
        hora_inicio = info.data.get("hora_inicio")
        if hora_inicio is not None and v <= hora_inicio:
            raise ValueError("hora_fin debe ser posterior a hora_inicio")
        return v


class ReservaCreate(ReservaBase):
    pass


class ReservaUpdate(BaseModel):
    fecha: Optional[date] = Field(
        default=None,
        description="Nueva fecha de la reserva",
        examples=["2026-06-02"],
    )
    hora_inicio: Optional[time] = Field(
        default=None,
        description="Nueva hora de inicio de la reserva",
        examples=["09:00:00"],
    )
    hora_fin: Optional[time] = Field(
        default=None,
        description="Nueva hora de fin de la reserva",
        examples=["11:00:00"],
    )
    estado: Optional[EstadoReserva] = Field(
        default=None,
        description="Nuevo estado de la reserva",
        examples=["cancelada"],
    )

    @field_validator("hora_fin")
    @classmethod
    def hora_fin_posterior(cls, v: Optional[time], info) -> Optional[time]:
        if v is not None and info.data.get("hora_inicio") is not None:
            hora_inicio = info.data["hora_inicio"]
            if v <= hora_inicio:
                raise ValueError("hora_fin debe ser posterior a hora_inicio")
        return v


class ReservaResponse(BaseModel):
    id: str = Field(alias="_id", description="Identificador único de la reserva")
    usuario_id: str = Field(description="Identificador del usuario")
    espacio_id: str = Field(description="Identificador del espacio")
    fecha: date = Field(description="Fecha de la reserva")
    hora_inicio: time = Field(description="Hora de inicio de la reserva")
    hora_fin: time = Field(description="Hora de fin de la reserva")
    estado: str = Field(description="Estado actual de la reserva")
    creado_en: datetime = Field(description="Fecha y hora de creación")
    actualizado_en: datetime = Field(description="Fecha y hora de última actualización")

    class Config:
        populate_by_name = True
        arbitrary_types_allowed = True
        json_schema_extra = {
            "example": {
                "_id": "664a1b2c3d4e5f6a7b8c9d10",
                "usuario_id": "664a1b2c3d4e5f6a7b8c9d0e",
                "espacio_id": "664a1b2c3d4e5f6a7b8c9d0f",
                "fecha": "2026-06-01",
                "hora_inicio": "08:00:00",
                "hora_fin": "10:00:00",
                "estado": "activa",
                "creado_en": "2026-05-25T12:00:00Z",
                "actualizado_en": "2026-05-25T12:00:00Z",
            }
        }
