from graph.state import MessagesState

def validation_node(state: MessagesState) -> MessagesState:
    content = state["agent_response"]["content"]

    if re.search(r"[A-Za-z]", content):
        return {
            "validation_result": "valid",
            "done": True
        }
    else:
        return {
            "validation_result": "invalid",
            "errors": ["Response failed regex validation"],
            "should_validate": False,
            "done": False
        }
