from bson import ObjectId
from pymongo.collection import Collection

from app.database import get_collection
from app.models.mensaje_model import mensaje_helper
from app.schemas.mensaje_schema import MensajeCreate, MensajeUpdate


collection: Collection = get_collection("mensajes")


def crear_mensaje(mensaje: MensajeCreate) -> dict:
    nuevo_mensaje = mensaje.model_dump()
    resultado = collection.insert_one(nuevo_mensaje)
    mensaje_creado = collection.find_one({"_id": resultado.inserted_id})
    return mensaje_helper(mensaje_creado)


def listar_mensajes() -> list[dict]:
    mensajes = collection.find()
    return [mensaje_helper(m) for m in mensajes]


def obtener_mensaje_por_id(mensaje_id: str) -> dict | None:
    if not ObjectId.is_valid(mensaje_id):
        return None
    mensaje = collection.find_one({"_id": ObjectId(mensaje_id)})
    return mensaje_helper(mensaje) if mensaje else None


def actualizar_mensaje(mensaje_id: str, datos: MensajeUpdate) -> dict | None:
    if not ObjectId.is_valid(mensaje_id):
        return None
    datos_actualizar = {k: v for k, v in datos.model_dump().items() if v is not None}
    if datos_actualizar:
        collection.update_one({"_id": ObjectId(mensaje_id)}, {"$set": datos_actualizar})
    mensaje_actualizado = collection.find_one({"_id": ObjectId(mensaje_id)})
    return mensaje_helper(mensaje_actualizado) if mensaje_actualizado else None


def eliminar_mensaje(mensaje_id: str) -> bool:
    if not ObjectId.is_valid(mensaje_id):
        return False
    resultado = collection.delete_one({"_id": ObjectId(mensaje_id)})
    return resultado.deleted_count == 1


def buscar_mensajes_por_conversacion(id_conversacion: str) -> list[dict]:
    mensajes = collection.find({"id_conversacion": id_conversacion})
    return [mensaje_helper(m) for m in mensajes]


def listar_mensajes_no_leidos(id_conversacion: str) -> list[dict]:
    mensajes = collection.find({"id_conversacion": id_conversacion, "leido": False})
    return [mensaje_helper(m) for m in mensajes]
