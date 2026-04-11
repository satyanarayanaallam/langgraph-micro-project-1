from typing import Dict, Any
import re

from langgraph.graph import StateGraph, END
from langgraph.prebuilt import ToolNode

# =========================
# 1. Mock LLM
# =========================
class MockLLM:
    def __init__(self):
        pass
    
    def __call__(self, state):
        """
        Very simple, deterministic behavior:
        - Looks at user_input
        - Decides which tool to call (as intent)
        - Returns a dict with 'intent' and 'content'
        """
        user_input = state.get("user_input", "").lower()

        if "flight" in user_input:
            intent = "search_flights"
        elif "weather" in user_input:
            intent = "get_weather"
        elif "budget" in user_input:
            intent = "calculate_budget"
        else:
            intent = "general_response"

        return {
            "intent": intent,
            "content": f"Mocked response for: {state.get('user_input', '')}"
        }

# =========================
# 2. Mock Tools
# =========================
def tool_search_flights(from_city: str, to_city: str, date: str) -> Dict[str, Any]:
    """Simulates a flight search tool."""
    return {
        "tool": "search_flights",
        "from_city": from_city,
        "to_city": to_city,
        "date": date,
        "flight_price": 350,
        "status": "success",
    }

def tool_get_weather(city: str) -> Dict[str, Any]:
    """Simulates a weather information tool."""
    return {
        "tool": "get_weather",
        "city": city,
        "weather": "Sunny",
        "temperature": 27,
        "status": "success",
    }

def tool_calculate_budget(flight_cost: int, hotel_cost: int) -> Dict[str, Any]:
    """Simulates a budget calculation tool."""
    total = flight_cost + hotel_cost
    return {
        "tool": "calculate_budget",
        "flight_cost": flight_cost,
        "hotel_cost": hotel_cost,
        "total_budget": total,
        "status": "success",
    }

# =========================
# 3. Nodes
# =========================

mock_llm = MockLLM()

def agent_node(state: Dict[str, Any]) -> Dict[str, Any]:
    """
    Calls MockLLM and stores its output in state["llm_response"].
    """
    llm_response = mock_llm(state)
    new_state = dict(state)
    new_state["llm_response"] = llm_response
    new_state["intent"] = llm_response["intent"]
    new_state["attempts"] = new_state.get("attempts", 0) + 1
    return new_state

def route_from_llm(state: Dict[str, Any]) -> str:
    """
    Router: decides which node to go to based on llm_response["intent"].
    """
    intent = state.get("intent", "general_response")

    if intent == "search_flights":
        return "search_flights"
    elif intent == "get_weather":
        return "get_weather"
    elif intent == "calculate_budget":
        return "calculate_budget"
    else:
        return "final_answer"

def validate_tool_output(state: Dict[str, Any]) -> Dict[str, Any]:
    """
    Simple sregex-like validation on tool_output.
    If something is off, you could raise or mark error.
    """
    output = state.get("tool_output", {})
    tool_name = output.get("tool")

    try:
        if tool_name == "search_flights":
            assert re.match(r"[A-Za-z]+", output["from_city"])
            assert re.match(r"[A-Za-z]+", output["to_city"])
            assert re.match(r"\d{4}-\d{2}-\d{2}", output["date"])
            assert isinstance(output["flight_price"], int)

        elif tool_name == "get_weather":
            assert re.match(r"[A-Za-z]+", output["city"])
            assert isinstance(output["temperature"], int)

        elif tool_name == "calculate_budget":
            assert isinstance(output["flight_cost"], int)
            assert isinstance(output["hotel_cost"], int)
            assert isinstance(output["total_budget"], int)

        validation_status = "valid"
        error = None

    except Exception as e:
        validation_status = "invalid"
        error = str(e)

    new_state = dict(state)
    new_state["validation"] = validation_status
    new_state["error"] = error
    return new_state

def final_answer_node(state: Dict[str, Any]) -> Dict[str, Any]:
    """
    Final aggregation node.
    """
    return {
        "response": state.get("llm_response"),
        "tool_output": state.get("tool_output"),
        "validation": state.get("validation", "not_validated"),
        "error": state.get("error"),
        "attempts": state.get("attempts", 1),
    }

# =========================
# 4. Build Tool Nodes
# =========================    

search_flights_node = ToolNode([tool_search_flights])
get_weather_node = ToolNode([tool_get_weather])
calculate_budget_node = ToolNode([tool_calculate_budget])

def wrap_tool_call(tool_func_node):
    """
    Wrap ToolNode so that:
    - It reads required params from state
    - Calls the tool
    - Stores result in state["tool_output"]
    """
    def _node(state: Dict[str, Any]) -> Dict[str, Any]:
        # For this micro project, we hardcode some params
        intent = state.get("intent")

        if intent == "search_flights":
            result = tool_func_node(
                from_city="Charlotte",
                to_city="New York",
                date="2026-04-10",
            )
        elif intent == "get_weather":
            result = tool_func_node(
                city="Charlotte",
            )
        elif intent == "calculate_budget":
            result = tool_func_node(
                flight_cost=350,
                hotel_cost=500,
            )
        else:
            result = {"tool": "none", "status": "skipped"}

        new_state = dict(state)
        new_state["tool_output"] = result
        return new_state

    return _node


search_flights_wrapped = wrap_tool_call(tool_search_flights)
get_weather_wrapped = wrap_tool_call(tool_get_weather)
calculate_budget_wrapped = wrap_tool_call(tool_calculate_budget)

# =========================
# 5. Build Graph
# =========================
def build_graph():
    builder = StateGraph(dict)

    # Nodes
    builder.add_node("agent", agent_node)
    builder.add_node("search_flights", search_flights_wrapped)
    builder.add_node("get_weather", get_weather_wrapped)
    builder.add_node("calculate_budget", calculate_budget_wrapped)
    builder.add_node("validate_tool", validate_tool_output)
    builder.add_node("final_answer", final_answer_node)

    # Entry
    builder.set_entry_point("agent")

# Edges
    builder.add_conditional_edges(
        "agent",
        route_from_llm,
        {
            "search_flights": "search_flights",
            "get_weather": "get_weather",
            "calculate_budget": "calculate_budget",
            "final_answer": "final_answer",
        },
    )

 # Tool → validator → final
    builder.add_edge("search_flights", "validate_tool")
    builder.add_edge("get_weather", "validate_tool")
    builder.add_edge("calculate_budget", "validate_tool")

    builder.add_edge("validate_tool", "final_answer")

    # Final
    builder.add_edge("final_answer", END)

    return builder.compile()

 # =========================
# 6. Example Run
# =========================

if __name__ == "__main__":
    graph = build_graph()

    # Try different inputs:
    examples = [
        "Book me a flight from Charlotte to New York",
        "What's the weather in Charlotte?",
        "Can you calculate my travel budget?",
        "Just say hello",
    ]

    for text in examples:
        print("\n==============================")
        print(f"USER: {text}")
        result = graph.invoke({"user_input": text})
        print("FINAL ANSWER:")
        print(result)      
