from typing import Optional

from pydantic import BaseModel, Field


class MensajeBase(BaseModel):
    id_conversacion: str = Field(..., examples=["conv_001"])
    id_emisor: str = Field(..., examples=["664f1a2b3c4d5e6f7a8b9c0d"])
    contenido: str = Field(..., min_length=1, max_length=1000, examples=["Hola, ¿cómo estás?"])
    fecha_envio: Optional[str] = Field(None, examples=["2024-06-01T10:30:00"])
    leido: bool = False


class MensajeCreate(MensajeBase):
    pass


class MensajeUpdate(BaseModel):
    contenido: Optional[str] = Field(None, min_length=1, max_length=1000)
    leido: Optional[bool] = None


class MensajeResponse(MensajeBase):
    id: str
