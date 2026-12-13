from agents.extensions.memory import MongoDBSession

from serendib.config import MONGODB_DB
from serendib.db import get_db


def get_session(customer_id: str) -> MongoDBSession:
    """Conversation memory for one customer, stored in MongoDB Atlas."""
    return MongoDBSession(
        customer_id,
        client=get_db().client,
        database=MONGODB_DB,
    )