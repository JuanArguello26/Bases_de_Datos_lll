from pydantic import BaseModel, Field, field_validator
from datetime import datetime
from typing import Optional


class EspacioBase(BaseModel):
    nombre: str = Field(
        ...,
        min_length=1,
        max_length=100,
        description="Nombre o código del espacio",
        examples=["Aula Magna B-203"],
    )
    capacidad: int = Field(
        ...,
        gt=0,
        description="Capacidad máxima de personas",
        examples=[40],
    )
    ubicacion: str = Field(
        ...,
        min_length=1,
        max_length=200,
        description="Ubicación física del espacio",
        examples=["Edificio B, segundo piso, ala norte"],
    )
    disponible: bool = Field(
        default=True,
        description="Indica si el espacio está disponible para reservar",
    )

    @field_validator("nombre")
    @classmethod
    def nombre_no_vacio(cls, v: str) -> str:
        stripped = v.strip()
        if not stripped:
            raise ValueError("El nombre no puede estar vacío")
        return stripped

    @field_validator("ubicacion")
    @classmethod
    def ubicacion_no_vacio(cls, v: str) -> str:
        stripped = v.strip()
        if not stripped:
            raise ValueError("La ubicación no puede estar vacía")
        return stripped


class EspacioCreate(EspacioBase):
    pass


class EspacioUpdate(BaseModel):
    nombre: Optional[str] = Field(
        default=None,
        min_length=1,
        max_length=100,
        description="Nombre o código del espacio",
        examples=["Aula Magna B-203"],
    )
    capacidad: Optional[int] = Field(
        default=None,
        gt=0,
        description="Capacidad máxima de personas",
        examples=[40],
    )
    ubicacion: Optional[str] = Field(
        default=None,
        min_length=1,
        max_length=200,
        description="Ubicación física del espacio",
        examples=["Edificio B, segundo piso, ala norte"],
    )
    disponible: Optional[bool] = Field(
        default=None,
        description="Indica si el espacio está disponible para reservar",
    )

    @field_validator("nombre")
    @classmethod
    def nombre_no_vacio(cls, v: Optional[str]) -> Optional[str]:
        if v is not None:
            stripped = v.strip()
            if not stripped:
                raise ValueError("El nombre no puede estar vacío")
            return stripped
        return v

    @field_validator("ubicacion")
    @classmethod
    def ubicacion_no_vacio(cls, v: Optional[str]) -> Optional[str]:
        if v is not None:
            stripped = v.strip()
            if not stripped:
                raise ValueError("La ubicación no puede estar vacía")
            return stripped
        return v


class EspacioResponse(BaseModel):
    id: str = Field(alias="_id", description="Identificador único del espacio")
    nombre: str = Field(description="Nombre o código del espacio")
    capacidad: int = Field(description="Capacidad máxima de personas")
    ubicacion: str = Field(description="Ubicación física del espacio")
    disponible: bool = Field(description="Indica si el espacio está disponible para reservar")
    creado_en: datetime = Field(description="Fecha y hora de creación")
    actualizado_en: datetime = Field(description="Fecha y hora de última actualización")

    class Config:
        populate_by_name = True
        arbitrary_types_allowed = True
        json_schema_extra = {
            "example": {
                "_id": "664a1b2c3d4e5f6a7b8c9d0f",
                "nombre": "Aula Magna B-203",
                "capacidad": 40,
                "ubicacion": "Edificio B, segundo piso, ala norte",
                "disponible": True,
                "creado_en": "2026-05-25T12:00:00Z",
                "actualizado_en": "2026-05-25T12:00:00Z",
            }
        }
