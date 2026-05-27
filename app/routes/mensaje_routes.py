from fastapi import APIRouter, HTTPException, Query, status

from app.schemas.mensaje_schema import MensajeCreate, MensajeResponse, MensajeUpdate
from app.services import mensaje_service


router = APIRouter(prefix="/mensajes", tags=["Mensajes"])


@router.post("/", response_model=MensajeResponse, status_code=status.HTTP_201_CREATED)
def crear_mensaje(mensaje: MensajeCreate):
    return mensaje_service.crear_mensaje(mensaje)


@router.get("/", response_model=list[MensajeResponse])
def listar_mensajes():
    return mensaje_service.listar_mensajes()


@router.get("/buscar", response_model=list[MensajeResponse])
def buscar_por_conversacion(
    id_conversacion: str = Query(..., description="ID de la conversación")
):
    return mensaje_service.buscar_mensajes_por_conversacion(id_conversacion)


@router.get("/no-leidos", response_model=list[MensajeResponse])
def mensajes_no_leidos(
    id_conversacion: str = Query(..., description="ID de la conversación")
):
    return mensaje_service.listar_mensajes_no_leidos(id_conversacion)


@router.get("/{mensaje_id}", response_model=MensajeResponse)
def obtener_mensaje(mensaje_id: str):
    mensaje = mensaje_service.obtener_mensaje_por_id(mensaje_id)
    if not mensaje:
        raise HTTPException(status_code=404, detail="Mensaje no encontrado")
    return mensaje


@router.put("/{mensaje_id}", response_model=MensajeResponse)
def actualizar_mensaje(mensaje_id: str, datos: MensajeUpdate):
    mensaje = mensaje_service.actualizar_mensaje(mensaje_id, datos)
    if not mensaje:
        raise HTTPException(status_code=404, detail="Mensaje no encontrado")
    return mensaje


@router.delete("/{mensaje_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_mensaje(mensaje_id: str):
    eliminado = mensaje_service.eliminar_mensaje(mensaje_id)
    if not eliminado:
        raise HTTPException(status_code=404, detail="Mensaje no encontrado")
    return None
