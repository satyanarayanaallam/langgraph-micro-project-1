from langgraph.graph import StateGraph, END
from graph.state import MessagesState
from graph.nodes.ingestion import ingestion_node
from graph.nodes.agent import agent_node
from graph.nodes.validation import validation_node
from graph.nodes.output import output_node
from graph.edges import should_run_validation
from langchain_core.messages import HumanMessage

def route_after_validation(state: MessagesState) -> str:
    if state.get("validation_result") == "valid":
        return "output"
    else:
        return "__end__"

def build_graph():
    builder = StateGraph(MessagesState)

    builder.add_node("ingestion", ingestion_node)
    builder.add_node("agent", agent_node)
    builder.add_node("validation", validation_node)
    builder.add_node("output", output_node)

    builder.set_entry_point("ingestion")

    builder.add_edge("ingestion", "agent")
    builder.add_edge("agent", "validation")

    builder.add_conditional_edges(
        "validation",
        route_after_validation,
        {
            "output": "output",
            "__end__": END,
        },
    )

    graph = builder.compile()
    return graph


if __name__ == "__main__":
    initial_state = {
        "messages": [HumanMessage(content="Hello, this is a test")],
        "session_id": "sess-1",
        "attempts": 0,
        }

    graph = build_graph()

    # 6. Test run
    result = graph.invoke({
        "messages": [HumanMessage(content="Hello test")],
        "session_id": "sess-1",
        "attempts": 0
    })

    print(result["final_answer"])