import redis

# Conexión a Redis local
redis_client = redis.Redis(host="localhost", port=6379, db=0, decode_responses=True)

CACHE_TTL = 300  # segundos (5 minutos)


def get_cache(key: str) -> str | None:
    """Obtiene un valor del caché de Redis."""
    try:
        return redis_client.get(key)
    except Exception:
        return None


def set_cache(key: str, value: str, ttl: int = CACHE_TTL) -> None:
    """Guarda un valor en Redis con tiempo de expiración."""
    try:
        redis_client.setex(key, ttl, value)
    except Exception:
        pass


def delete_cache(key: str) -> None:
    """Elimina una clave del caché."""
    try:
        redis_client.delete(key)
    except Exception:
        pass


def delete_pattern(pattern: str) -> None:
    """Elimina todas las claves que coincidan con un patrón."""
    try:
        keys = redis_client.keys(pattern)
        if keys:
            redis_client.delete(*keys)
    except Exception:
        pass
