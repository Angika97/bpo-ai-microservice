import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

#  Cliente Groq (reemplaza OpenAI)
client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def analizar_solicitud(texto: str, company_config: dict) -> str:
    """
    Analiza una solicitud usando IA y devuelve JSON
    """
 # Prompt que se envía al modelo con instrucciones
    prompt = f"""
    Eres un sistema experto en gestión de solicitudes de clientes para múltiples compañías.

    Tu tarea es analizar una solicitud y devolver una respuesta estructurada en JSON con toda la información necesaria para su procesamiento.

    ### INFORMACIÓN DE LA COMPAÑÍA
    {company_config}

    ### TAREA
    Analiza la solicitud y determina:

    - tipo de solicitud
    - prioridad
    - siguiente paso
    - justificación

    ### TIPOS PERMITIDOS
    - Incidente técnico
    - Consulta
    - Queja
    - Solicitud administrativa

    ### PRIORIDAD
    - Alta
    - Media
    - Baja

    ### SIGUIENTE PASO
    - GESTION_EXTERNA
    - RESPUESTA_DIRECTA
    - CIERRE_POR_INFORMACION_INSUFICIENTE

    ### REGLAS
    - Usa la configuración de la compañía para tomar decisiones
    - Si hay fallas técnicas → prioridad alta
    - Si hay inconformidad → prioridad media
    - Si es consulta → prioridad baja
    - Si falta información → cerrar
    - Si requiere intervención especializada → GESTION_EXTERNA
    - No inventes valores fuera de las listas permitidas
    - No agregues texto fuera del JSON

    ### VALIDACIÓN INTERNA (OBLIGATORIA)
    Antes de responder:
    - Verifica que el JSON esté bien formado
    - Verifica que todos los campos estén presentes
    - Si no estás seguro, usa valores conservadores:
    tipo: "Solicitud administrativa"
    prioridad: "Baja"
    proximo_paso: "RESPUESTA_DIRECTA"
    - La justificación debe ser clara, específica y basada en el contenido de la solicitud
    - Evita repetir frases genéricas como "falta de información"
    - Explica brevemente el motivo de la clasificación
    ### FORMATO DE RESPUESTA

    Responde SOLO con JSON válido:

    {{
    "tipo": "UNA_CATEGORIA",
    "prioridad": "NIVEL",
    "proximo_paso": "ACCION",
    "justificacion": "BREVE EXPLICACION"
    }}

    ### SOLICITUD
    \"\"\"{texto}\"\"\"
    """

    try:
        # Llamada al modelo de IA
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {
                    "role": "system",
                    "content": "Responde SOLO con JSON válido. No agregues texto."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0  # Respuesta más precisa
        )
        # Retorna la respuesta generada
        return response.choices[0].message.content.strip()

    except Exception as e:
        # Muestra error para validar respuesta de IA
        print("❌ ERROR GROQ:", str(e))
        return """
{
  "tipo": "Solicitud administrativa",
  "prioridad": "Baja",
  "proximo_paso": "RESPUESTA_DIRECTA",
  "justificacion": "Error al procesar con IA"
}
"""