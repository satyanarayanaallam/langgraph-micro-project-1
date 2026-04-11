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

    def mock_llm(prompt: str) -> dict:
        # You can customize this later
        return {
            "intent": "general_response",
            "content": f"Mocked response for: {prompt}"
        }    
