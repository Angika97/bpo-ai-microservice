def validar_solicitud(texto: str) -> bool:
    return texto is not None and len(texto.strip()) > 0