from pydantic import BaseModel
from datetime import datetime


class SolicitudInput(BaseModel):
    compania: str
    solicitud_id: str
    solicitud_descripcion: str


class SolicitudOutput(BaseModel):
    compania: str
    solicitud_id: str
    solicitud_fecha: datetime
    solicitud_tipo: str
    solicitud_prioridad: str
    solicitud_id_cliente: str | None = None
    solicitud_tipo_id_cliente: str | None = None
    solicitud_id_plataforma_externa: str | None = None
    proximo_paso: str
    justificacion: str
    estado: str