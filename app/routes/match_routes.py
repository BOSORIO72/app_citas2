from fastapi import APIRouter, HTTPException, Query, status

from app.schemas.match_schema import MatchCreate, MatchResponse, MatchUpdate
from app.services import match_service


router = APIRouter(prefix="/matches", tags=["Matches"])


@router.post("/", response_model=MatchResponse, status_code=status.HTTP_201_CREATED)
def crear_match(match: MatchCreate):
    return match_service.crear_match(match)


@router.get("/", response_model=list[MatchResponse])
def listar_matches():
    return match_service.listar_matches()


@router.get("/activos", response_model=list[MatchResponse])
def listar_matches_activos():
    return match_service.listar_matches_activos()


@router.get("/buscar", response_model=list[MatchResponse])
def buscar_matches_por_perfil(
    id_perfil: str = Query(..., description="ID del perfil para buscar sus matches")
):
    return match_service.buscar_matches_por_perfil(id_perfil)


@router.get("/{match_id}", response_model=MatchResponse)
def obtener_match(match_id: str):
    match = match_service.obtener_match_por_id(match_id)
    if not match:
        raise HTTPException(status_code=404, detail="Match no encontrado")
    return match


@router.put("/{match_id}", response_model=MatchResponse)
def actualizar_match(match_id: str, datos: MatchUpdate):
    match = match_service.actualizar_match(match_id, datos)
    if not match:
        raise HTTPException(status_code=404, detail="Match no encontrado")
    return match


@router.delete("/{match_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_match(match_id: str):
    eliminado = match_service.eliminar_match(match_id)
    if not eliminado:
        raise HTTPException(status_code=404, detail="Match no encontrado")
    return None
