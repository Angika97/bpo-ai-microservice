from sqlalchemy import Column, Integer, String, Text
from app.db.database import Base


class Company(Base):
    __tablename__ = "companies"

    id = Column(Integer, primary_key=True, index=True)# ID único
    nombre = Column(String, unique=True, index=True)# Nombre único 
    configuracion = Column(Text)# Configuración en formato JSON (como texto)