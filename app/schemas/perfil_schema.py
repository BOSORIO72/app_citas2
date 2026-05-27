from typing import List, Optional

from pydantic import BaseModel, Field


class PerfilBase(BaseModel):
    nombre: str = Field(..., min_length=2, max_length=80, examples=["Laura Gómez"])
    edad: int = Field(..., ge=18, le=99, examples=[25])
    ciudad: str = Field(..., min_length=2, max_length=60, examples=["Bogotá"])
    intereses: List[str] = Field(default=[], examples=[["música", "viajes", "café"]])
    biografia: str = Field(..., min_length=5, max_length=300, examples=["Amante de los viajes y la buena música."])
    activo: bool = True


class PerfilCreate(PerfilBase):
    pass


class PerfilUpdate(BaseModel):
    nombre: Optional[str] = Field(None, min_length=2, max_length=80)
    edad: Optional[int] = Field(None, ge=18, le=99)
    ciudad: Optional[str] = Field(None, min_length=2, max_length=60)
    intereses: Optional[List[str]] = None
    biografia: Optional[str] = Field(None, min_length=5, max_length=300)
    activo: Optional[bool] = None


class PerfilResponse(PerfilBase):
    id: str
