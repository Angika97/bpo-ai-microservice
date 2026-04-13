import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    APP_NAME = "BPO AI Microservice"
    VERSION = "1.0.0"

    #  API KEYS
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")

    #  MODELO IA
    MODEL_NAME = "llama-3.1-70b-versatile"

    #  BASE DE DATOS
    DATABASE_URL = "sqlite:///./companies.db"

    #  OTROS
    DEBUG = True


settings = Settings()