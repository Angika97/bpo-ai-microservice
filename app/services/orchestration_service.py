from datetime import datetime
from app.services.validation_service import validar_solicitud
from app.services.classification_service import analizar_con_ia
from app.services.company_service import obtener_configuracion_empresa
from app.adapters.external_platform_adapter import crear_caso_externo


# Control simple de duplicados (en memoria)
PROCESSED_IDS = set()


def construir_respuesta_base(data):
    """
    Construye una respuesta base consistente para todos los casos
    """
    return {
        "compania": data.compania,
        "solicitud_id": data.solicitud_id,
        "solicitud_fecha": datetime.now(), # Fecha actual
        "solicitud_tipo": "N/A",
        "solicitud_prioridad": "N/A",
        "solicitud_id_plataforma_externa": None,
        "proximo_paso": None,
        "justificacion": None,
        "estado": None
    }


def procesar_solicitud(data):
    # Inicializa respuesta
    response = construir_respuesta_base(data)

    #  1. Validar duplicados
    if data.solicitud_id in PROCESSED_IDS:
        response.update({
            "proximo_paso": "DUPLICADO",
            "justificacion": "La solicitud ya fue procesada previamente.",
            "estado": "rechazado"
        })
        return response

    PROCESSED_IDS.add(data.solicitud_id)

    # 2. Obtener configuración desde BD
    company_config = obtener_configuracion_empresa(data.compania)

    if not company_config:
        response.update({
            "proximo_paso": "EMPRESA_NO_IDENTIFICADA",
            "justificacion": "La compañía no está configurada en el sistema.",
            "estado": "error"
        })
        return response

    #  3. Validación mínima
    if not validar_solicitud(data.solicitud_descripcion):
        response.update({
            "proximo_paso": "CIERRE_POR_INFORMACION_INSUFICIENTE",
            "justificacion": "La solicitud no contiene información suficiente.",
            "estado": "cerrado"
        })
        return response

    # IA analiza 
    resultado_ia = analizar_con_ia(
        data.solicitud_descripcion,
        company_config
    )
    # Extrae valores con defaults por seguridad
    tipo = resultado_ia.get("tipo", "Solicitud administrativa")
    prioridad = resultado_ia.get("prioridad", "Baja")
    decision = resultado_ia.get("proximo_paso", "RESPUESTA_DIRECTA")
    justificacion = resultado_ia.get("justificacion", "Procesado por IA")

    # Actualiza respuesta con resultados de IA
    response.update({
        "solicitud_tipo": tipo,
        "solicitud_prioridad": prioridad,
        "proximo_paso": decision,
        "justificacion": justificacion
    })

    #  5. Gestión externa si aplica
    if decision == "GESTION_EXTERNA":
        try:
            id_externo = crear_caso_externo()# Crea caso en sistema externo
            response["solicitud_id_plataforma_externa"] = id_externo
            response["estado"] = "pendiente"
        except Exception:
            response.update({
                "proximo_paso": "ERROR_PLATAFORMA_EXTERNA",
                "justificacion": "Error al crear el caso en plataforma externa.",
                "estado": "error"
            })
            return response
    else:
        # Si no va a sistema externo, se cierra
        response["estado"] = "cerrado"

    return response