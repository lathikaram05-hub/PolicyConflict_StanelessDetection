from fastapi import APIRouter
from pydantic import BaseModel
from app.services.llm import llm_service
from app.database.connection import db_service

router = APIRouter()

class ChatRequest(BaseModel):
    query: str

@router.post("/")
async def chat_with_policies(req: ChatRequest):
    # Perform semantic search on FAISS vector store
    from app.database.vector_store import vector_store
    search_results = vector_store.search(req.query, k=3)
    
    context_parts = []
    for res in search_results:
        title = res["metadata"].get("policy_title", "Unknown Policy")
        # In a real app, we'd retrieve the exact text paragraph linked to this metadata.
        # For the demo, we indicate it was retrieved via semantic search.
        context_parts.append(f"[{title}] Semantic Match (Score: {res['score']:.2f})")
    
    if not context_parts:
        # Fallback to general policy text if nothing in FAISS yet
        policies = await db_service.find("policies")
        for p in policies[:2]:
            title = p.get("metadata", {}).get("title", "Unknown Policy")
            text = p.get("content_text", "")[:300]
            context_parts.append(f"[{title}]: {text}")

    context = "\n".join(context_parts) if context_parts else "No policies available."
    
    response = llm_service.generate_answer(req.query, context)
    return response
