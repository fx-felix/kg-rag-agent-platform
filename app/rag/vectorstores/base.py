from abc import ABC, abstractmethod


class BaseVectorStoreAdapter(ABC):
    backend_name: str

    @abstractmethod
    def connect(self) -> None:
        """Initialize backend connection."""

    @abstractmethod
    def healthcheck(self) -> dict[str, str]:
        """Return backend health metadata."""

