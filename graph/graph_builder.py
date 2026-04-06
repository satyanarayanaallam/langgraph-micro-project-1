from langgraph.graph import StateGraph, END
from graph.state import MessagesState
from graph.nodes.ingestion import ingestion_node
from graph.nodes.agent import agent_node
from graph.nodes.validation import validation_node
from graph.nodes.output import output_node
from graph.edges import should_run_validation

def build_graph():
    graph = StateGraph(MessagesState)
    print("GRAPH BUILDER CALLED")

    # Register nodes
    graph.add_node("ingestion", ingestion_node)
    graph.add_node("agent", agent_node)
    graph.add_node("validation", validation_node)
    graph.add_node("output", output_node)

    # Edges
    graph.set_entry_point("ingestion")
    graph.add_edge("ingestion", "agent")

    graph.add_conditional_edges(
        "agent",
        should_run_validation,
        {
            True: "validation",
            False: "output"
        }
    )

    graph.add_edge("validation", "output")
    graph.add_edge("output", END)

    return graph.compile()
