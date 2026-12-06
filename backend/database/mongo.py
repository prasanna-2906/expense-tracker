from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase

from config import DB_NAME, MONGO_URI

_client: AsyncIOMotorClient | None = None


def connect() -> None:
    global _client
    _client = AsyncIOMotorClient(MONGO_URI)


async def init_indexes() -> None:
    db = get_db()
    await db["expenses"].create_index("date")
    # One budget per category per month.
    await db["budgets"].create_index([("category", 1), ("month", 1)], unique=True)


def get_db() -> AsyncIOMotorDatabase:
    if _client is None:
        raise RuntimeError("Database client is not connected")
    return _client[DB_NAME]


def close() -> None:
    if _client is not None:
        _client.close()
