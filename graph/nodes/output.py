from graph.state import MessagesState

def output_node(state: MessagesState):
    agent_resp = state.get("agent_response", {})
    validation = state.get("validation_result", "")

    final = {
        "response": agent_resp,
        "validation": validation
    }

    return {
        "final_answer": final,
        "done": True
    }
