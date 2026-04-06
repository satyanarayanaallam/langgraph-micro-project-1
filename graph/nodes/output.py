from graph.state import MessagesState

def output_node(state: MessagesState):
    final_text = state["messages"][-1].content

    return {
        "final_answer": final_text,
        "finak_answer": final_text,
        "validation_result": state.get("validation_result"),
        "errors": state.get("errors", []),
        "attempts": state.get("attempts", 0)
    }
