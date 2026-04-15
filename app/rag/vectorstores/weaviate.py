from app.core.config import settings
from app.rag.vectorstores.base import BaseVectorStoreAdapter


class WeaviateVectorStoreAdapter(BaseVectorStoreAdapter):
    backend_name = "weaviate"

    def connect(self) -> None:
        # Reserved for Weaviate client initialization.
        return None

    def healthcheck(self) -> dict[str, str]:
        return {
            "backend": self.backend_name,
            "uri": settings.weaviate_url,
            "status": "not_connected",
        }

