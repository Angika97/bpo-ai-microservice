import json
import re
from app.adapters.llm_adapter import analizar_solicitud


# Valores permitidos para validación
TIPOS_VALIDOS = [
    "Incidente técnico",
    "Consulta",
    "Queja",
    "Solicitud administrativa"
]

PRIORIDADES_VALIDAS = ["Alta", "Media", "Baja"]

PASOS_VALIDOS = [
    "GESTION_EXTERNA",
    "RESPUESTA_DIRECTA",
    "CIERRE_POR_INFORMACION_INSUFICIENTE"
]


def limpiar_respuesta(respuesta: str) -> str:
    """
    Extrae el JSON de la respuesta del modelo (por si viene con texto extra)
    """
    match = re.search(r'\{.*\}', respuesta, re.DOTALL)# Busca bloque JSON
    return match.group(0) if match else ""# Retorna JSON limpio o vacío si no encuentra nada


def fallback_respuesta():
    """
    Respuesta segura en caso de error
    """
    return {
        "tipo": "Solicitud administrativa",
        "prioridad": "Baja",
        "proximo_paso": "RESPUESTA_DIRECTA",
        "justificacion": "No se pudo procesar correctamente la solicitud con IA"
    }


def validar_respuesta(data: dict) -> bool:
    """
    Valida que la respuesta tenga valores correctos
    """
    return (
        data.get("tipo") in TIPOS_VALIDOS and  # Tipo válido
        data.get("prioridad") in PRIORIDADES_VALIDAS and  # Prioridad válida
        data.get("proximo_paso") in PASOS_VALIDOS and # Acción válida
        isinstance(data.get("justificacion"), str) # Justificación debe ser string
    )


def analizar_con_ia(texto: str, company_config: dict) -> dict:
    """
    Función principal: usa IA para analizar la solicitud
    """

    try:
        # 1. Llamado a IA con el texto de la solicitud y configuración de empresa
        respuesta = analizar_solicitud(texto, company_config)
        print("🔍 RESPUESTA IA:", respuesta)
        # 2. Limpia la respuesta (extrae solo el JSON)
        respuesta_limpia = limpiar_respuesta(respuesta)

        # Si no se pudo extraer JSON, se usa fallback
        if not respuesta_limpia:
            return fallback_respuesta()

        # Convertir a JSON
        data = json.loads(respuesta_limpia)

        #  Validación fuerte
        if not validar_respuesta(data):
            return fallback_respuesta()

        return data

    except Exception:
        return fallback_respuesta()