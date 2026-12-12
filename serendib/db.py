from pymongo import AsyncMongoClient
from serendib.config import MONGODB_URI, MONGODB_DB

_client = None


def get_db():
    """Return the Serendib database, creating the client on first use."""
    global _client
    if _client is None:
        _client = AsyncMongoClient(MONGODB_URI)
    return _client[MONGODB_DB]


async def ping_db():
    await get_db().client.admin.command("ping")