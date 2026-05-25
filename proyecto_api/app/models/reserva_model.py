from pydantic import BaseModel, Field
from datetime import date, time, datetime, timezone
from typing import Optional
from app.utils.bson import document_from_mongo, document_to_mongo


class ReservaModel(BaseModel):
    id: Optional[str] = Field(default=None, alias="_id")
    usuario_id: str
    espacio_id: str
    fecha: date
    hora_inicio: time
    hora_fin: time
    estado: str = "activa"
    creado_en: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    actualizado_en: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    class Config:
        populate_by_name = True
        arbitrary_types_allowed = True
        json_encoders = {
            datetime: lambda v: v.isoformat(),
            date: lambda v: v.isoformat(),
            time: lambda v: v.isoformat(),
        }

    @classmethod
    def from_mongo(cls, doc: dict) -> "ReservaModel":
        return cls(**document_from_mongo(doc))

    def to_mongo(self, exclude_id: bool = False) -> dict:
        data = self.model_dump(by_alias=True, exclude={"id"} if exclude_id else set())
        return document_to_mongo(data)

    def update_timestamp(self):
        self.actualizado_en = datetime.now(timezone.utc)
