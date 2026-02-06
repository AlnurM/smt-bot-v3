"""
MongoDB connection and collection naming. Uses MONGODB_URI from config (env).
No credentials hard-coded.
"""
from typing import Optional

from pymongo import MongoClient
from pymongo.database import Database

# Import config from parent package to avoid circular import at module level
def _get_uri() -> Optional[str]:
    from backend import config as backend_config
    return backend_config.MONGODB_URI


# Collection names (single source of truth)
COLLECTION_CANDLES = "candles"
COLLECTION_SMC_LEVELS = "smc_levels"
COLLECTION_TRADE_LOGS = "trade_logs"

_client: Optional[MongoClient] = None


def get_client() -> MongoClient:
    """Return a MongoClient. Uses MONGODB_URI from env."""
    global _client
    uri = _get_uri()
    if not uri:
        raise RuntimeError("MONGODB_URI is not set")
    if _client is None:
        _client = MongoClient(uri)
    return _client


def get_db(db_name: str = "smtbot") -> Database:
    """Return the application database. Default name: smtbot."""
    return get_client()[db_name]


def get_candles_collection():
    return get_db()[COLLECTION_CANDLES]


def get_smc_levels_collection():
    return get_db()[COLLECTION_SMC_LEVELS]


def get_trade_logs_collection():
    return get_db()[COLLECTION_TRADE_LOGS]


def test_insert_read() -> bool:
    """
    Basic insert/read test. Returns True if ok.
    Call this with MONGODB_URI set (e.g. local or test MongoDB).
    """
    try:
        coll = get_db("smtbot_test")[COLLECTION_SMC_LEVELS]
        doc = {"_test": True, "label": "integration_test"}
        coll.delete_many({"_test": True})
        coll.insert_one(doc)
        found = coll.find_one({"_test": True})
        coll.delete_many({"_test": True})
        return found is not None and found.get("label") == "integration_test"
    except Exception:
        return False
