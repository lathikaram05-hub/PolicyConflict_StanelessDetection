from fastapi import APIRouter, UploadFile, File, HTTPException
from typing import List
from app.services.parser import parser_service
from app.services.analyzer import analyzer_service
from app.database.connection import db_service
from app.database.vector_store import vector_store

router = APIRouter()

@router.post("/upload")
async def upload_policy(file: UploadFile = File(...)):
    content = await file.read()
    parsed_data = parser_service.parse_file(file.filename, content)
    
    # Save to database
    policy_id = await db_service.insert_one("policies", parsed_data)
    parsed_data["id"] = policy_id
    
    # Add to FAISS Vector Store
    obligations = parsed_data.get("obligations", [])
    if obligations:
        texts = [ob.get("original_text", "") for ob in obligations]
        metas = [{"policy_id": policy_id, "policy_title": parsed_data.get("metadata", {}).get("title")} for _ in obligations]
        vector_store.add_texts(texts, metas)
    
    return {"message": "Policy uploaded, parsed, and vectorized successfully", "policy": parsed_data}

@router.get("/")
async def list_policies():
    policies = await db_service.find("policies")
    for p in policies:
        p["id"] = p.pop("_id", None)
    return policies

@router.get("/analysis")
async def analyze_all_policies():
    policies = await db_service.find("policies")
    analysis = analyzer_service.analyze_policies(policies)
    return analysis
