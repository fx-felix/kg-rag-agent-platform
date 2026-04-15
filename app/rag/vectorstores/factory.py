from app.rag.vectorstores.base import BaseVectorStoreAdapter
from app.rag.vectorstores.milvus import MilvusVectorStoreAdapter
from app.rag.vectorstores.weaviate import WeaviateVectorStoreAdapter


def get_vector_store(backend: str) -> BaseVectorStoreAdapter:
    normalized_backend = backend.strip().lower()

    if normalized_backend == "milvus":
        return MilvusVectorStoreAdapter()
    if normalized_backend == "weaviate":
        return WeaviateVectorStoreAdapter()

    raise ValueError(f"Unsupported vector store backend: {backend}")

