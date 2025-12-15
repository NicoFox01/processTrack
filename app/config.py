from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    """Configuración de la aplicación usando variables de entorno"""
    
    app_name: str = "ProcessTrack API"
    debug: bool = False
    
    # Agrega aquí tus variables de entorno
    # database_url: str = ""
    # secret_key: str = ""
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


@lru_cache()
def get_settings() -> Settings:
    """Obtiene la configuración cacheada"""
    return Settings()
