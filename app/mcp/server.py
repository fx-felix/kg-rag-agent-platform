from app.core.config import settings
from app.tools.registry import ToolRegistry


class MCPServerManager:
    """Placeholder for exposing local tools through MCP."""

    def __init__(self, registry: ToolRegistry | None = None) -> None:
        self.registry = registry or ToolRegistry()

    def describe(self) -> dict[str, object]:
        return {
            "module": "mcp",
            "server_name": settings.mcp_server_name,
            "host": settings.mcp_server_host,
            "port": settings.mcp_server_port,
            "tools": self.registry.list_tools(),
            "status": "placeholder",
        }

