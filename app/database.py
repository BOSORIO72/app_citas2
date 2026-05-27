from pymongo import MongoClient
from pymongo.collection import Collection

from app.core.config import settings


client = MongoClient(settings.MONGO_URI)
database = client[settings.MONGO_DB_NAME]


def get_collection(collection_name: str) -> Collection:
    """Retorna una colección de MongoDB."""
    return database[collection_name]


def check_connection() -> None:
    """Hace ping a MongoDB para validar la conexión."""
    client.admin.command("ping")
    print("✅ Conexión a MongoDB exitosa")
