class ToolRegistry:
    """Simple placeholder registry for future function calling tools."""

    def __init__(self) -> None:
        self._tools: dict[str, dict[str, str]] = {}

    def register(self, name: str, description: str) -> None:
        self._tools[name] = {"name": name, "description": description}

    def list_tools(self) -> list[dict[str, str]]:
        return list(self._tools.values())

