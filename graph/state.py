from typing import List, Optional, Annotated
from typing_extensions import TypedDict
from langgraph.graph.message import add_messages
from langchain_core.messages import BaseMessage
from typing import Dict, Any

class MessagesState(TypedDict, total=False):
    messages: Annotated[List[BaseMessage], add_messages]

    # Metadata
    session_id: str
    attempts: int

    # Error handling
    errors: List[str]

    # Intermediate
    ingested_text: str
    agent_response: Dict
    validation_result: str

    # Routing
    should_validate: bool
    done: bool

    # Final
    final_answer: Dict
