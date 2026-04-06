from graph.state import MessagesState
def ingestion_node(state: MessagesState)->MessagesState:
     # Ensure attempts exists
     attempts = state.get("attempts", 0) + 1

     # Ensure errors list exists
     errors = state.get("errors", [])

     # Ensure should_validate default
     should_validate = False

     return {
          "attempts": attempts,
          "errors": errors,
          "should_validate": should_validate,
     }
    