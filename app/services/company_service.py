import json
from app.db.database import SessionLocal
from app.models.company import Company


def obtener_configuracion_empresa(nombre: str):
    """
    Obtiene la configuración de una empresa desde la base de datos
    """

    db = SessionLocal()# Crea una sesión de BD

    try:
        # Busca la empresa por nombre
        empresa = db.query(Company).filter(Company.nombre == nombre).first()

        # Si no existe, retorna None
        if not empresa:
            return None
        # Convierte la configuración (JSON string) a diccionario
        return json.loads(empresa.configuracion)

    finally:
        db.close()