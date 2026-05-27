def match_helper(match: dict) -> dict:
    """Convierte el documento de MongoDB en un diccionario apto para JSON."""
    return {
        "id": str(match["_id"]),
        "id_perfil_1": match.get("id_perfil_1"),
        "id_perfil_2": match.get("id_perfil_2"),
        "activo": match.get("activo", True),
        "fecha_match": str(match.get("fecha_match", "")),
    }
