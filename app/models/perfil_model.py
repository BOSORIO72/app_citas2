def perfil_helper(perfil: dict) -> dict:
    """Convierte el documento de MongoDB en un diccionario apto para JSON."""
    return {
        "id": str(perfil["_id"]),
        "nombre": perfil.get("nombre"),
        "edad": perfil.get("edad"),
        "ciudad": perfil.get("ciudad"),
        "intereses": perfil.get("intereses", []),
        "biografia": perfil.get("biografia"),
        "activo": perfil.get("activo", True),
    }
