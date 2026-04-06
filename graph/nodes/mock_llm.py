class MockLLM:
    """
    A simple deterministic mock LLM for testing LangGraph flows.
    """

    def __init__(self):
        pass

    def generate(self, prompt: str) -> str:
        # Deterministic behavior for testing
        if "validate" in prompt.lower():
            return "This is a response that requires validation."
        return "This is a normal response."
