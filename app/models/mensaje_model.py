def mensaje_helper(mensaje: dict) -> dict:
    """Convierte el documento de MongoDB en un diccionario apto para JSON."""
    return {
        "id": str(mensaje["_id"]),
        "id_conversacion": mensaje.get("id_conversacion"),
        "id_emisor": mensaje.get("id_emisor"),
        "contenido": mensaje.get("contenido"),
        "fecha_envio": str(mensaje.get("fecha_envio", "")),
        "leido": mensaje.get("leido", False),
    }
