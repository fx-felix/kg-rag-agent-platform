class KGConstructionPipeline:
    """Placeholder for the knowledge graph build workflow."""

    steps = [
        "document_parse",
        "chunking",
        "entity_extraction",
        "relation_extraction",
        "triple_generation",
        "validation",
        "fusion",
        "persistence",
    ]

    def describe(self) -> dict[str, object]:
        return {
            "module": "kg",
            "status": "placeholder",
            "steps": self.steps,
        }

