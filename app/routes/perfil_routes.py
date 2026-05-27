from fastapi import APIRouter, HTTPException, Query, status

from app.schemas.perfil_schema import PerfilCreate, PerfilResponse, PerfilUpdate
from app.services import perfil_service


router = APIRouter(prefix="/perfiles", tags=["Perfiles"])


@router.post("/", response_model=PerfilResponse, status_code=status.HTTP_201_CREATED)
def crear_perfil(perfil: PerfilCreate):
    return perfil_service.crear_perfil(perfil)


@router.get("/", response_model=list[PerfilResponse])
def listar_perfiles():
    return perfil_service.listar_perfiles()


@router.get("/buscar/edad", response_model=list[PerfilResponse])
def buscar_por_edad(
    edad_min: int = Query(..., ge=18, description="Edad mínima"),
    edad_max: int = Query(..., le=99, description="Edad máxima"),
):
    if edad_min > edad_max:
        raise HTTPException(status_code=400, detail="edad_min no puede ser mayor que edad_max")
    return perfil_service.buscar_perfiles_por_edad(edad_min, edad_max)


@router.get("/buscar/ciudad", response_model=list[PerfilResponse])
def buscar_por_ciudad(ciudad: str = Query(..., min_length=2, description="Ciudad del perfil")):
    return perfil_service.buscar_perfiles_por_ciudad(ciudad)


@router.get("/buscar/interes", response_model=list[PerfilResponse])
def buscar_por_interes(interes: str = Query(..., min_length=2, description="Interés a buscar")):
    return perfil_service.buscar_perfiles_por_interes(interes)


@router.get("/{perfil_id}", response_model=PerfilResponse)
def obtener_perfil(perfil_id: str):
    perfil = perfil_service.obtener_perfil_por_id(perfil_id)
    if not perfil:
        raise HTTPException(status_code=404, detail="Perfil no encontrado")
    return perfil


@router.put("/{perfil_id}", response_model=PerfilResponse)
def actualizar_perfil(perfil_id: str, datos: PerfilUpdate):
    perfil = perfil_service.actualizar_perfil(perfil_id, datos)
    if not perfil:
        raise HTTPException(status_code=404, detail="Perfil no encontrado")
    return perfil


@router.delete("/{perfil_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_perfil(perfil_id: str):
    eliminado = perfil_service.eliminar_perfil(perfil_id)
    if not eliminado:
        raise HTTPException(status_code=404, detail="Perfil no encontrado")
    return None
