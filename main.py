from typing import List, Dict, Optional
from typing_extensions import TypedDict, Annotated
from langchain_core.messages import BaseMessage, HumanMessage
from langgraph.graph import StateGraph, END, add_messages
import re


# ============================================================
# 1. STATE DEFINITION
# ============================================================

class MessagesState(TypedDict, total=False):
    messages: Annotated[List[BaseMessage], add_messages]

    # Metadata
    session_id: str
    attempts: int
    max_attempts: int

    # Error handling
    errors: List[str]
    last_error: Optional[str]

    # Intermediate states
    ingested_text: str
    agent_response: Dict
    validation_result: str

    # Routing flags
    should_validate: bool
    done: bool

    # Final output
    final_answer: Dict


# ============================================================
# 2. MOCK LLM
# ============================================================

def mock_llm(prompt: str) -> dict:
    return {
        "intent": "general_response",
        "content": f"Mocked response for: {prompt}"
    }


# ============================================================
# 3. NODE IMPLEMENTATIONS
# ============================================================

def ingestion_node(state: MessagesState) -> dict:
    user_msg = state["messages"][-1].content
    return {
        "ingested_text": user_msg
    }


def agent_node(state: MessagesState) -> dict:
    user_text = state.get("ingested_text", "")
    attempts = state.get("attempts", 0)

    # Simulate failure every 3rd attempt
    if attempts % 3 == 2:
        return {
            "last_error": "Mock LLM temporary failure",
            "attempts": attempts + 1,
            "should_validate": False
        }

    response = mock_llm(user_text)

    return {
        "agent_response": response,
        "should_validate": True,
        "attempts": attempts + 1,
        "last_error": None
    }


def validation_node(state: MessagesState) -> dict:
    content = state["agent_response"]["content"]

    # Simple regex validation
    if re.search(r"[A-Za-z]", content):
        return {
            "validation_result": "valid",
            "done": False
        }

    errors = state.get("errors", [])
    errors.append("Regex validation failed")

    return {
        "validation_result": "invalid",
        "errors": errors,
        "last_error": "Validation failed"
    }


def output_node(state: MessagesState) -> dict:
    agent_resp = state.get("agent_response", {})
    validation = state.get("validation_result", "")
    last_error = state.get("last_error")

    final = {
        "response": agent_resp,
        "validation": validation,
        "error": last_error,
        "attempts": state.get("attempts", 0)
    }

    return {
        "final_answer": final,
        "done": True
    }


# ============================================================
# 4. ROUTING FUNCTIONS
# ============================================================

def route_after_agent(state: MessagesState) -> str:
    # If agent failed
    if state.get("last_error"):
        if state["attempts"] < state["max_attempts"]:
            return "agent"   # retry
        else:
            return "output"  # give up
    return "validation"


def route_after_validation(state: MessagesState) -> str:
    if state.get("validation_result") == "valid":
        return "output"

    # validation failed → retry agent if possible
    if state["attempts"] < state["max_attempts"]:
        return "agent"

    return "__end__"


# ============================================================
# 5. GRAPH ASSEMBLY
# ============================================================

builder = StateGraph(MessagesState)

builder.add_node("ingestion", ingestion_node)
builder.add_node("agent", agent_node)
builder.add_node("validation", validation_node)
builder.add_node("output", output_node)

builder.set_entry_point("ingestion")

builder.add_edge("ingestion", "agent")

builder.add_conditional_edges(
    "agent",
    route_after_agent,
    {
        "agent": "agent",
        "validation": "validation",
        "output": "output"
    }
)

builder.add_conditional_edges(
    "validation",
    route_after_validation,
    {
        "output": "output",
        "agent": "agent",
        "__end__": END
    }
)

graph = builder.compile()


# ============================================================
# 6. TEST RUN
# ============================================================

if __name__ == "__main__":
    initial_state = {
        "messages": [HumanMessage(content="Hello, this is a test")],
        "session_id": "sess-1",
        "attempts": 0,
        "max_attempts": 5,
        "errors": []
    }

    result = graph.invoke(initial_state)
    print("\nFINAL ANSWER:\n", result["final_answer"])
