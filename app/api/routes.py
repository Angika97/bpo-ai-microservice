from fastapi import APIRouter, HTTPException
from app.models.schemas import SolicitudInput, SolicitudOutput
from app.services.orchestration_service import procesar_solicitud

router = APIRouter()


@router.post("/procesar_solicitud", response_model=SolicitudOutput)
def procesar(data: SolicitudInput):
    try:
        resultado = procesar_solicitud(data)
        return resultado
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))