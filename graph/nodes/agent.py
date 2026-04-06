from graph.state import MessagesState
from graph.nodes.mock_llm import MockLLM
from langchain_core.messages import AIMessage

llm = MockLLM()

def agent_node(state: MessagesState) -> MessagesState:
    # Call LLM using the latest user message
    last_message = state["messages"][-1].content
    response = llm.generate(last_message)

    # Return reducer-friendly updates (do not return/mutate full messages history)
    return {
        "messages": [AIMessage(content=response)],
        "should_validate": "requires validation" in response.lower(),
    }
