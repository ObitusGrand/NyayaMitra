import chromadb
from chromadb import Collection
from chromadb.api import ClientAPI

from app.core.config import settings


def get_chroma_client() -> ClientAPI:
    return chromadb.HttpClient(
        host=settings.chroma_host,
        port=settings.chroma_port,
        ssl=settings.chroma_ssl,
    )


def get_indian_statutes_collection() -> Collection:
    client = get_chroma_client()
    return client.get_or_create_collection(name=settings.chroma_collection)
