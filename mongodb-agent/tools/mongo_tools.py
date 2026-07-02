from pymongo import MongoClient
from langchain.tools import tool

from config import MONGO_URI, DB_NAME


client = MongoClient(MONGO_URI)

db = client[DB_NAME]
print(db.list_collection_names())

user = db["Users"].find_one(
    {"email": "deletedaccount@cosmofeed.com"}
)

print(user)


@tool
def mongo_query(
    collection_name: str,
    field_name: str,
    value: str,
):
    """
    Search MongoDB collection.

    Args:
        collection_name: Collection to search.
        field_name: Field name.
        value: Value to match.
    """

    collection = db[collection_name]

    result = collection.find_one(
        {field_name: value},
        {"_id": 0}
    )

    if not result:
        return "No data found"

    return str(result)