from pydantic_settings import BaseSettings
import os
from pathlib import Path

class Settings(BaseSettings):
    PROJECT_NAME: str = "AI Policy Guardian"
    API_V1_STR: str = "/api/v1"
    
    # Database
    MONGODB_URL: str = os.getenv("MONGODB_URL", "mongodb://localhost:27017")
    DATABASE_NAME: str = "policy_guardian_db"
    
    # Models
    USE_MOCK_LLM: bool = os.getenv("USE_MOCK_LLM", "True").lower() in ["true", "1", "yes"]
    EMBEDDING_MODEL: str = "BAAI/bge-small-en-v1.5"
    LLM_MODEL: str = "Qwen/Qwen2.5-3B-Instruct"
    
    # Paths
    BASE_DIR: Path = Path(__file__).resolve().parent.parent.parent
    UPLOAD_DIR: Path = BASE_DIR / "data" / "uploads"
    VECTOR_DB_PATH: Path = BASE_DIR / "data" / "vector_db"
    LOCAL_DB_FALLBACK_PATH: Path = BASE_DIR / "data" / "db_fallback"
    
    class Config:
        env_file = ".env"

settings = Settings()

# Ensure directories exist
settings.UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
settings.VECTOR_DB_PATH.mkdir(parents=True, exist_ok=True)
settings.LOCAL_DB_FALLBACK_PATH.mkdir(parents=True, exist_ok=True)
