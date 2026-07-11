"""
=========================================================
Application Configuration
=========================================================

Central configuration file for the entire application.

Loads:

• Environment variables
• Folder paths
• HuggingFace model names
• MongoDB settings
• FAISS paths
• Upload configuration
"""

from pathlib import Path
from dotenv import load_dotenv
import os

# =========================================================
# Base Directory
# =========================================================

BASE_DIR = Path(__file__).resolve().parents[2]

load_dotenv(BASE_DIR / ".env")

# =========================================================
# Application
# =========================================================

PROJECT_NAME = "AI Policy Guardian"

VERSION = "1.0.0"

API_PREFIX = "/api"

# =========================================================
# Directories
# =========================================================

UPLOAD_DIR = BASE_DIR / "uploads"

REPORT_DIR = BASE_DIR / "reports"

VECTOR_DB_DIR = BASE_DIR / "vectorstore"

LOG_DIR = BASE_DIR / "logs"

for folder in [

    UPLOAD_DIR,

    REPORT_DIR,

    VECTOR_DB_DIR,

    LOG_DIR

]:

    folder.mkdir(

        exist_ok=True,

        parents=True

    )

# =========================================================
# HuggingFace
# =========================================================

LLM_MODEL = os.getenv(

    "LLM_MODEL",

    "Qwen/Qwen2.5-3B-Instruct"

)

EMBEDDING_MODEL = os.getenv(

    "EMBEDDING_MODEL",

    "BAAI/bge-small-en-v1.5"

)

DEVICE = os.getenv(

    "DEVICE",

    "cpu"

)

# =========================================================
# MongoDB
# =========================================================

MONGO_URI = os.getenv(

    "MONGO_URI",

    "mongodb://localhost:27017"

)

DATABASE_NAME = "policy_guardian"

# =========================================================
# Upload
# =========================================================

MAX_FILE_SIZE = 20 * 1024 * 1024

SUPPORTED_EXTENSIONS = {

    ".pdf",

    ".docx",

    ".txt",

    ".md",

    ".csv"

}

# =========================================================
# FAISS
# =========================================================

FAISS_INDEX = VECTOR_DB_DIR / "policy.index"

FAISS_METADATA = VECTOR_DB_DIR / "metadata.pkl"

# =========================================================
# Report
# =========================================================

REPORT_NAME = "Policy_Audit_Report.pdf"