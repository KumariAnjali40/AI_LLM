import os
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, OperationFailure
from dotenv import load_dotenv

load_dotenv()

_client = None


def get_client() -> MongoClient:
    global _client
    if _client is None:
        uri = os.getenv("MONGODB_URI", "mongodb://localhost:27017")
        _client = MongoClient(uri, serverSelectionTimeoutMS=8000)
        _client.admin.command("ping")
    return _client


def get_database():
    db_name = os.getenv("MONGODB_DATABASE")
    if not db_name:
        raise ValueError("MONGODB_DATABASE is not set in .env")
    return get_client()[db_name]


def get_schema() -> dict:
    """
    Return a compact schema: only non-empty collections, field names only.
    Also captures one sample doc for key collections that have platformFee or Email.
    """
    db = get_database()
    schema = {}
    for name in sorted(db.list_collection_names()):
        count = db[name].estimated_document_count()
        if count == 0:
            continue
        sample = db[name].find_one({})
        if not sample:
            continue
        fields = [f for f in sample.keys() if f != "_id"]
        entry = {
            "document_count": count,
            "fields": fields,
        }
        # Include a redacted sample for collections that carry platformFee or Email
        if any(k in fields for k in ("platformFee", "Email", "email", "PlatformFee")):
            redacted = {k: str(v)[:80] for k, v in sample.items() if k != "_id"}
            entry["sample"] = redacted
        schema[name] = entry
    return schema


def run_query(code: str):
    """
    Execute a pymongo expression that uses `db` (pymongo Database).
    Returns list, dict, int, or str.
    """
    db = get_database()
    local_ns = {"db": db}
    result = eval(code, {"__builtins__": {}}, local_ns)
    if hasattr(result, "__iter__") and not isinstance(result, (str, dict)):
        return list(result)
    return result
