from typing import List, Optional, Annotated
from typing_extensions import TypedDict
from langgraph.graph.message import add_messages

class MessagesState(TypedDict,total=False):
    messages: Annotated[List, add_messages]
    session_id: str
    attempts: int
    validation_result: Optional[str]
    errors: List[str]
    should_validate: bool
    final_answer: str
    finak_answer: str
