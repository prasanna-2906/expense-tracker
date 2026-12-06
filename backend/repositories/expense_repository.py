"""Data Access Layer: the only place that talks to the 'expenses' collection."""
from typing import Optional

from bson import ObjectId
from pymongo import ReturnDocument
from bson.errors import InvalidId
from motor.motor_asyncio import AsyncIOMotorDatabase

from utils.helpers import month_range


def _oid(value: str) -> Optional[ObjectId]:
    try:
        return ObjectId(value)
    except (InvalidId, TypeError):
        return None


def _to_dict(doc: dict) -> dict:
    doc = dict(doc)
    doc["id"] = str(doc.pop("_id"))
    return doc


class ExpenseRepository:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.col = db["expenses"]

    async def insert(self, data: dict) -> dict:
        result = await self.col.insert_one(dict(data))
        return {**data, "id": str(result.inserted_id)}

    async def find(self, month: Optional[str] = None, category: Optional[str] = None) -> list[dict]:
        query: dict = {}
        if month:
            start, end = month_range(month)
            query["date"] = {"$gte": start, "$lte": end}
        if category:
            query["category"] = category
        cursor = self.col.find(query).sort([("date", -1), ("_id", -1)])
        return [_to_dict(d) async for d in cursor]

    async def get(self, expense_id: str) -> Optional[dict]:
        oid = _oid(expense_id)
        doc = await self.col.find_one({"_id": oid}) if oid else None
        return _to_dict(doc) if doc else None

    async def update(self, expense_id: str, data: dict) -> Optional[dict]:
        oid = _oid(expense_id)
        if not oid:
            return None
        doc = await self.col.find_one_and_update(
            {"_id": oid}, {"$set": data}, return_document=ReturnDocument.AFTER
        )
        return _to_dict(doc) if doc else None

    async def delete(self, expense_id: str) -> bool:
        oid = _oid(expense_id)
        if not oid:
            return False
        result = await self.col.delete_one({"_id": oid})
        return result.deleted_count == 1

    async def totals_by_category(self, month: str) -> dict[str, float]:
        start, end = month_range(month)
        pipeline = [
            {"$match": {"date": {"$gte": start, "$lte": end}}},
            {"$group": {"_id": "$category", "total": {"$sum": "$amount"}}},
        ]
        return {row["_id"]: round(row["total"], 2) async for row in self.col.aggregate(pipeline)}
