import json
from typing import Any
from bson import ObjectId
from datetime import datetime, date, time


def str_from_objectid(obj_id: Any) -> str:
    if isinstance(obj_id, ObjectId):
        return str(obj_id)
    if isinstance(obj_id, str):
        return obj_id
    raise TypeError(f"Expected ObjectId or str, got {type(obj_id)}")


def py_object_id(value: Any) -> ObjectId:
    if isinstance(value, ObjectId):
        return value
    if isinstance(value, str):
        return ObjectId(value)
    raise TypeError(f"Expected ObjectId or str, got {type(value)}")


def serialize_document(doc: dict) -> dict:
    serialized = {}
    for key, value in doc.items():
        if isinstance(value, ObjectId):
            serialized[key] = str(value)
        elif isinstance(value, datetime):
            serialized[key] = value.isoformat()
        elif isinstance(value, date):
            serialized[key] = value.isoformat()
        elif isinstance(value, time):
            serialized[key] = value.isoformat()
        elif isinstance(value, dict):
            serialized[key] = serialize_document(value)
        elif isinstance(value, list):
            serialized[key] = [
                serialize_document(item) if isinstance(item, dict) else item
                for item in value
            ]
        else:
            serialized[key] = value
    if "_id" in serialized and "id" not in serialized:
        serialized["id"] = serialized.pop("_id")
    return serialized


def serialize_documents(docs: list[dict]) -> list[dict]:
    return [serialize_document(doc) for doc in docs]


def document_from_mongo(doc: dict) -> dict:
    if not doc:
        return {}
    result = {}
    for key, value in doc.items():
        if key == "_id":
            result["id"] = str(value)
        elif isinstance(value, ObjectId):
            result[key] = str(value)
        elif isinstance(value, datetime):
            result[key] = value
        elif isinstance(value, dict):
            result[key] = document_from_mongo(value)
        elif isinstance(value, list):
            result[key] = [
                document_from_mongo(item) if isinstance(item, dict) else item
                for item in value
            ]
        else:
            result[key] = value
    return result


def document_to_mongo(data: dict) -> dict:
    mongo_doc = {}
    for key, value in data.items():
        if key == "id":
            mongo_doc["_id"] = ObjectId(value) if value else ObjectId()
        elif key == "_id" and isinstance(value, str):
            mongo_doc["_id"] = ObjectId(value)
        elif isinstance(value, datetime):
            mongo_doc[key] = value
        elif isinstance(value, date):
            mongo_doc[key] = value.isoformat()
        elif isinstance(value, time):
            mongo_doc[key] = value.isoformat()
        elif isinstance(value, dict):
            mongo_doc[key] = document_to_mongo(value)
        elif isinstance(value, list):
            mongo_doc[key] = [
                document_to_mongo(item) if isinstance(item, dict) else item
                for item in value
            ]
        else:
            mongo_doc[key] = value
    return mongo_doc


class MongoJSONEncoder(json.JSONEncoder):
    def default(self, obj: Any) -> Any:
        if isinstance(obj, ObjectId):
            return str(obj)
        if isinstance(obj, datetime):
            return obj.isoformat()
        if isinstance(obj, date):
            return obj.isoformat()
        if isinstance(obj, time):
            return obj.isoformat()
        return super().default(obj)
