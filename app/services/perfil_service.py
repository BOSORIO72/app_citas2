import json

from bson import ObjectId
from pymongo.collection import Collection

from app.database import get_collection
from app.models.perfil_model import perfil_helper
from app.redis_client import delete_cache, delete_pattern, get_cache, set_cache
from app.schemas.perfil_schema import PerfilCreate, PerfilUpdate


collection: Collection = get_collection("perfiles")


def crear_perfil(perfil: PerfilCreate) -> dict:
    nuevo_perfil = perfil.model_dump()
    resultado = collection.insert_one(nuevo_perfil)
    perfil_creado = collection.find_one({"_id": resultado.inserted_id})
    data = perfil_helper(perfil_creado)

    # Guardar en caché individual y limpiar caché de lista
    set_cache(f"perfil:{data['id']}", json.dumps(data))
    delete_cache("perfiles:todos")

    return data


def listar_perfiles() -> list[dict]:
    # Intentar desde caché
    cached = get_cache("perfiles:todos")
    if cached:
        print("✅ [REDIS] Lista de perfiles desde caché")
        return json.loads(cached)

    # Si no hay caché, buscar en MongoDB
    print("🍃 [MONGO] Lista de perfiles desde base de datos")
    perfiles = [perfil_helper(p) for p in collection.find()]
    set_cache("perfiles:todos", json.dumps(perfiles))
    return perfiles


def obtener_perfil_por_id(perfil_id: str) -> dict | None:
    if not ObjectId.is_valid(perfil_id):
        return None

    # Intentar desde caché
    cached = get_cache(f"perfil:{perfil_id}")
    if cached:
        print(f"✅ [REDIS] Perfil {perfil_id} desde caché")
        return json.loads(cached)

    # Si no hay caché, buscar en MongoDB
    print(f"🍃 [MONGO] Perfil {perfil_id} desde base de datos")
    perfil = collection.find_one({"_id": ObjectId(perfil_id)})
    if perfil:
        data = perfil_helper(perfil)
        set_cache(f"perfil:{perfil_id}", json.dumps(data))
        return data
    return None


def actualizar_perfil(perfil_id: str, datos: PerfilUpdate) -> dict | None:
    if not ObjectId.is_valid(perfil_id):
        return None
    datos_actualizar = {k: v for k, v in datos.model_dump().items() if v is not None}
    if datos_actualizar:
        collection.update_one({"_id": ObjectId(perfil_id)}, {"$set": datos_actualizar})

    perfil_actualizado = collection.find_one({"_id": ObjectId(perfil_id)})
    if perfil_actualizado:
        data = perfil_helper(perfil_actualizado)
        # Actualizar caché individual y limpiar lista
        set_cache(f"perfil:{perfil_id}", json.dumps(data))
        delete_cache("perfiles:todos")
        return data
    return None


def eliminar_perfil(perfil_id: str) -> bool:
    if not ObjectId.is_valid(perfil_id):
        return False
    resultado = collection.delete_one({"_id": ObjectId(perfil_id)})
    if resultado.deleted_count == 1:
        # Limpiar caché individual y lista
        delete_cache(f"perfil:{perfil_id}")
        delete_cache("perfiles:todos")
        return True
    return False


def buscar_perfiles_por_edad(edad_min: int, edad_max: int) -> list[dict]:
    perfiles = collection.find({"edad": {"$gte": edad_min, "$lte": edad_max}})
    return [perfil_helper(p) for p in perfiles]


def buscar_perfiles_por_ciudad(ciudad: str) -> list[dict]:
    perfiles = collection.find({"ciudad": {"$regex": ciudad, "$options": "i"}})
    return [perfil_helper(p) for p in perfiles]


def buscar_perfiles_por_interes(interes: str) -> list[dict]:
    perfiles = collection.find({"intereses": {"$regex": interes, "$options": "i"}})
    return [perfil_helper(p) for p in perfiles]
