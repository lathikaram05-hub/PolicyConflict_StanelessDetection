from fastapi import APIRouter
from app.api.endpoints import policies, chat, reports

api_router = APIRouter()
api_router.include_router(policies.router, prefix="/policies", tags=["policies"])
api_router.include_router(chat.router, prefix="/chat", tags=["chat"])
api_router.include_router(reports.router, prefix="/reports", tags=["reports"])
