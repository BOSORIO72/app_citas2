from bson import ObjectId
from pymongo.collection import Collection

from app.database import get_collection
from app.models.match_model import match_helper
from app.schemas.match_schema import MatchCreate, MatchUpdate


collection: Collection = get_collection("matches")


def crear_match(match: MatchCreate) -> dict:
    nuevo_match = match.model_dump()
    resultado = collection.insert_one(nuevo_match)
    match_creado = collection.find_one({"_id": resultado.inserted_id})
    return match_helper(match_creado)


def listar_matches() -> list[dict]:
    matches = collection.find()
    return [match_helper(m) for m in matches]


def obtener_match_por_id(match_id: str) -> dict | None:
    if not ObjectId.is_valid(match_id):
        return None
    match = collection.find_one({"_id": ObjectId(match_id)})
    return match_helper(match) if match else None


def actualizar_match(match_id: str, datos: MatchUpdate) -> dict | None:
    if not ObjectId.is_valid(match_id):
        return None
    datos_actualizar = {k: v for k, v in datos.model_dump().items() if v is not None}
    if datos_actualizar:
        collection.update_one({"_id": ObjectId(match_id)}, {"$set": datos_actualizar})
    match_actualizado = collection.find_one({"_id": ObjectId(match_id)})
    return match_helper(match_actualizado) if match_actualizado else None


def eliminar_match(match_id: str) -> bool:
    if not ObjectId.is_valid(match_id):
        return False
    resultado = collection.delete_one({"_id": ObjectId(match_id)})
    return resultado.deleted_count == 1


def buscar_matches_por_perfil(id_perfil: str) -> list[dict]:
    matches = collection.find({
        "$or": [
            {"id_perfil_1": id_perfil},
            {"id_perfil_2": id_perfil}
        ]
    })
    return [match_helper(m) for m in matches]


def listar_matches_activos() -> list[dict]:
    matches = collection.find({"activo": True})
    return [match_helper(m) for m in matches]
