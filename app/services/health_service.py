from app.core.config import settings
from app.models.schemas.common import HealthResponse


class HealthService:
    def get_health(self) -> HealthResponse:
        return HealthResponse(
            status="ok",
            app_name=settings.app_name,
            version=settings.app_version,
            environment=settings.app_env,
        )

