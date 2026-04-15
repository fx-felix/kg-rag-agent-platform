from app.core.config import settings
from app.rag.vectorstores.base import BaseVectorStoreAdapter


class MilvusVectorStoreAdapter(BaseVectorStoreAdapter):
    backend_name = "milvus"

    def connect(self) -> None:
        # Reserved for pymilvus client initialization.
        return None

    def healthcheck(self) -> dict[str, str]:
        return {
            "backend": self.backend_name,
            "uri": settings.milvus_uri,
            "status": "not_connected",
        }

