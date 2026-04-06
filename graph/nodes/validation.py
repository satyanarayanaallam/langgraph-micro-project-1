from graph.state import MessagesState

def validation_node(state: MessagesState) -> MessagesState:
    # Inspect last assistant message and update validation metadata
    last_assistant_msg = state["messages"][-1].content
    errors = list(state.get("errors", []))

    if "requires validation" in last_assistant_msg.lower():
        errors.append("Mock validation error: content requires validation.")
        return {
            "validation_result": "Validation failed",
            "errors": errors,
        }
    else:
        return {
            "validation_result": "Validation passed",
            "errors": errors,
        }
