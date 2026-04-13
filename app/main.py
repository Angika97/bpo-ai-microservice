from fastapi import FastAPI
from app.api.routes import router
from app.db.database import SessionLocal
from app.models.company import Company
import json

from app.db.database import Base, engine
from app.models.company import Company

app = FastAPI(
    title="BPO AI Microservice",
    description="Microservicio para automatización de solicitudes con IA",
    version="1.0.0"
)

# 🔥 Crear tablas automáticamente
Base.metadata.create_all(bind=engine)

# Registrar rutas
app.include_router(router)


@app.get("/")
def root():
    return {"message": "Microservicio activo 🚀"}
