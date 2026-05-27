from typing import Optional

from pydantic import BaseModel, Field


class MatchBase(BaseModel):
    id_perfil_1: str = Field(..., examples=["664f1a2b3c4d5e6f7a8b9c0d"])
    id_perfil_2: str = Field(..., examples=["664f1a2b3c4d5e6f7a8b9c0e"])
    activo: bool = True
    fecha_match: Optional[str] = Field(None, examples=["2024-06-01"])


class MatchCreate(MatchBase):
    pass


class MatchUpdate(BaseModel):
    activo: Optional[bool] = None
    fecha_match: Optional[str] = None


class MatchResponse(MatchBase):
    id: str
