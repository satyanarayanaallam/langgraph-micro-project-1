from graph.state import MessagesState
from graph.nodes.mock_llm import MockLLM
from langchain_core.messages import AIMessage

llm = MockLLM()

def agent_node(state: MessagesState) -> MessagesState:
    user_text = state.get("ingested_text", "")
    response = llm.mock_llm(user_text)
    return {
        "agent_response": response,
        "should_validate": True
    }
