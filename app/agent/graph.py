class AgentGraphBuilder:
    """Placeholder for future LangGraph workflow construction."""

    def build_qa_graph(self) -> dict[str, object]:
        return {
            "module": "agent",
            "framework": "langgraph",
            "status": "placeholder",
            "workflow": [
                "retrieve",
                "graph_lookup",
                "tool_call",
                "answer_generation",
            ],
        }

