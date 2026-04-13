from app.db.database import SessionLocal
from app.models.company import Company
import json


def seed_data():
    db = SessionLocal()

    try:
        existe = db.query(Company).filter(
            Company.nombre == "GASES DEL ORINOCO"
        ).first()

        if not existe:
            empresa = Company(
                nombre="GASES DEL ORINOCO",
                configuracion=json.dumps({
                    "requiere_externo": ["Incidente técnico"],
                    "descripcion": "Empresa de gas"
                })
            )

            db.add(empresa)
            db.commit()
            print("🌱 Empresa creada automáticamente")
        else:
            print("✅ Empresa ya existe")

    finally:
        db.close()