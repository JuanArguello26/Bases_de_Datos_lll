from pydantic import BaseModel, Field, EmailStr, field_validator
from datetime import datetime
from typing import Optional


class UsuarioBase(BaseModel):
    nombre: str = Field(
        ...,
        min_length=1,
        max_length=100,
        description="Nombre completo del usuario",
        examples=["Juan Pérez"],
    )
    correo: EmailStr = Field(
        ...,
        description="Correo electrónico institucional",
        examples=["juan.perez@universidad.edu"],
    )
    telefono: Optional[str] = Field(
        default=None,
        min_length=7,
        max_length=20,
        description="Número de teléfono de contacto",
        examples=["+52 55 1234 5678"],
    )

    @field_validator("nombre")
    @classmethod
    def nombre_no_vacio(cls, v: str) -> str:
        stripped = v.strip()
        if not stripped:
            raise ValueError("El nombre no puede estar vacío")
        return stripped

    @field_validator("telefono")
    @classmethod
    def telefono_no_vacio(cls, v: Optional[str]) -> Optional[str]:
        if v is not None:
            stripped = v.strip()
            if not stripped:
                raise ValueError("El teléfono no puede estar vacío")
            return stripped
        return v


class UsuarioCreate(UsuarioBase):
    pass


class UsuarioUpdate(BaseModel):
    nombre: Optional[str] = Field(
        default=None,
        min_length=1,
        max_length=100,
        description="Nombre completo del usuario",
        examples=["Juan Pérez"],
    )
    correo: Optional[EmailStr] = Field(
        default=None,
        description="Correo electrónico institucional",
        examples=["juan.perez@universidad.edu"],
    )
    telefono: Optional[str] = Field(
        default=None,
        min_length=7,
        max_length=20,
        description="Número de teléfono de contacto",
        examples=["+52 55 1234 5678"],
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

    @field_validator("telefono")
    @classmethod
    def telefono_no_vacio(cls, v: Optional[str]) -> Optional[str]:
        if v is not None:
            stripped = v.strip()
            if not stripped:
                raise ValueError("El teléfono no puede estar vacío")
            return stripped
        return v


class UsuarioResponse(BaseModel):
    id: str = Field(alias="_id", description="Identificador único del usuario")
    nombre: str = Field(description="Nombre completo del usuario")
    correo: str = Field(description="Correo electrónico institucional")
    telefono: Optional[str] = Field(default=None, description="Número de teléfono de contacto")
    creado_en: datetime = Field(description="Fecha y hora de creación")
    actualizado_en: datetime = Field(description="Fecha y hora de última actualización")

    class Config:
        populate_by_name = True
        arbitrary_types_allowed = True
        json_schema_extra = {
            "example": {
                "_id": "664a1b2c3d4e5f6a7b8c9d0e",
                "nombre": "Juan Pérez",
                "correo": "juan.perez@universidad.edu",
                "telefono": "+52 55 1234 5678",
                "creado_en": "2026-05-25T12:00:00Z",
                "actualizado_en": "2026-05-25T12:00:00Z",
            }
        }
