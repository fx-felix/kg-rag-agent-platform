from app.core.config import settings
from app.rag.vectorstores.factory import get_vector_store


class RAGPipeline:
    """Placeholder entry for retrieval and answer generation orchestration."""

    def __init__(self) -> None:
        self.vector_store = get_vector_store(settings.vector_store_backend)

    def describe(self) -> dict[str, str]:
        return {
            "module": "rag",
            "vector_store_backend": self.vector_store.backend_name,
            "status": "placeholder",
        }

