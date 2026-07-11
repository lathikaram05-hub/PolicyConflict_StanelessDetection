import json
import uuid
import os
from typing import List, Dict, Any, Optional
from motor.motor_asyncio import AsyncIOMotorClient
from pymongo.errors import ConnectionFailure
from app.core.config import settings

class DatabaseService:
    def __init__(self):
        self.use_fallback = True  # Default to True to guarantee execution for hackathon
        self.client = None
        self.db = None
        
        try:
            self.client = AsyncIOMotorClient(settings.MONGODB_URL, serverSelectionTimeoutMS=2000)
            self.db = self.client[settings.DATABASE_NAME]
            print("MongoDB client initialized. Using local JSON fallback by default for hackathon resilience.")
        except Exception as e:
            print(f"MongoDB connection failed: {e}. Falling back to local JSON database.")

    async def insert_one(self, collection: str, document: Dict[str, Any]) -> str:
        if not document.get("_id"):
            document["_id"] = str(uuid.uuid4())
            
        if self.use_fallback:
            path = settings.LOCAL_DB_FALLBACK_PATH / f"{collection}.json"
            data = []
            if path.exists():
                with open(path, "r", encoding="utf-8") as f:
                    try:
                        data = json.load(f)
                    except json.JSONDecodeError:
                        data = []
            data.append(document)
            with open(path, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=4)
            return document["_id"]
        else:
            result = await self.db[collection].insert_one(document)
            return str(result.inserted_id)

    async def find(self, collection: str, query: Dict[str, Any] = None) -> List[Dict[str, Any]]:
        query = query or {}
        if self.use_fallback:
            path = settings.LOCAL_DB_FALLBACK_PATH / f"{collection}.json"
            if not path.exists():
                return []
            with open(path, "r", encoding="utf-8") as f:
                try:
                    data = json.load(f)
                except json.JSONDecodeError:
                    return []
            
            results = []
            for item in data:
                match = True
                for k, v in query.items():
                    if item.get(k) != v:
                        match = False
                        break
                if match:
                    results.append(item)
            return results
        else:
            cursor = self.db[collection].find(query)
            results = await cursor.to_list(length=1000)
            return results

    async def find_one(self, collection: str, query: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        results = await self.find(collection, query)
        return results[0] if results else None
        
    async def delete_one(self, collection: str, query: Dict[str, Any]) -> bool:
        if self.use_fallback:
            path = settings.LOCAL_DB_FALLBACK_PATH / f"{collection}.json"
            if not path.exists():
                return False
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
            original_len = len(data)
            for i, item in enumerate(data):
                match = True
                for k, v in query.items():
                    if item.get(k) != v:
                        match = False
                        break
                if match:
                    del data[i]
                    break
            with open(path, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=4)
            return len(data) < original_len
        else:
            result = await self.db[collection].delete_one(query)
            return result.deleted_count > 0

db_service = DatabaseService()
