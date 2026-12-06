"""Data Access Layer: the only place that talks to the 'budgets' collection."""
from typing import Optional

from bson import ObjectId
from pymongo import ReturnDocument
from bson.errors import InvalidId
from motor.motor_asyncio import AsyncIOMotorDatabase


def _to_dict(doc: dict) -> dict:
    doc = dict(doc)
    doc["id"] = str(doc.pop("_id"))
    return doc


class BudgetRepository:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.col = db["budgets"]

    async def upsert(self, category: str, month: str, limit: float) -> dict:
        """Create the budget, or replace the limit if one already exists for that category and month."""
        doc = await self.col.find_one_and_update(
            {"category": category, "month": month},
            {"$set": {"limit": limit}},
            upsert=True,
            return_document=ReturnDocument.AFTER,
        )
        return _to_dict(doc)

    async def find_by_month(self, month: str) -> list[dict]:
        return [_to_dict(d) async for d in self.col.find({"month": month}).sort("category", 1)]

    async def delete(self, budget_id: str) -> bool:
        try:
            oid = ObjectId(budget_id)
        except (InvalidId, TypeError):
            return False
        result = await self.col.delete_one({"_id": oid})
        return result.deleted_count == 1
