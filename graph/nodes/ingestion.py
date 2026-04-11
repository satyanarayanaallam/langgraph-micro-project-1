from graph.state import MessagesState
def ingestion_node(state: MessagesState)->MessagesState:
    user_msg = state["messages"][-1].content
    return {
        "ingested_text": user_msg
    }
    