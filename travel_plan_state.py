from typing import List, Optional
from typing_extensions import TypedDict, Annotated
from langchain_core.messages import BaseMessage
from langgraph.graph import add_messages
from datetime import datetime


class MessagesState(TypedDict, total=False):
    messages: Annotated[List[BaseMessage], add_messages]

    # Metadata
    session_id: str
    attempts: int

    # Intermediate states
    extracted_intent: "IntentState"
    research_state: "ResearchState"
    validation_result: Optional[str]

    # Routing flags
    should_validate: bool
    should_research: bool
    done: bool

    # Error handling
    errors: List[str]

    # Final output
    final_answer: "ItineraryState"


class IntentState(TypedDict, total=False):
    destination: str
    from_date: datetime
    to_date: datetime
    num_travelers: int
    preferences: str


class ResearchState(TypedDict, total=False):
    flight_options: List["FlightOption"]
    hotel_options: List["HotelOption"]
    weather_forecast: str
    estimated_cost: float


class FlightOption(TypedDict):
    airline: str
    departure_time: datetime
    arrival_time: datetime
    price: float


class HotelOption(TypedDict):
    name: str
    check_in: datetime
    check_out: datetime
    price_per_night: float


class ItineraryState(TypedDict):
    destination: str
    from_date: datetime
    to_date: datetime
    num_travelers: int
    preferences: str
    flight_option: FlightOption
    hotel_option: HotelOption
    weather_forecast: str
    estimated_cost: float


------------------Scenario 2---------------------------

class MessagesState(TypedDict, total=False):
    messages: Annotated[List[BaseMessage], add_messages]

    # Metadata
    session_id: str
    attempts: int

    # Error handling
    errors: List[str]

    # Intermediate states
    extracted_intent: "ExtractState"
    retrieved_info: "RetrieveState"
    human_feedback: "HumanFeedbackState"

    #Routing flags
    should_retrieve: bool
    should_regenerate: bool

    #Final output
    final_answer: str


 class ExtractState(TypedDict, total=False):
    domain: str
    question_type: str
    required_depth: str


class RetrieveState(TypedDict, total=False):
    documents: List[str]
    metadata: List[Dict[str, str]]
    confidence_score: List[float]


class HumanFeedbackState(str, Enum):
    WRONG = "this is wrong"
    REGENERATE = "regenerate"
    MORE_DETAIL = "add more detail"
    USE_SOURCE = "use source X instead"

-------------------Scenario 3---------------------------

from typing import List, Dict, Optional
from typing_extensions import TypedDict, Annotated
from langchain_core.messages import BaseMessage
from langgraph.graph import add_messages
from enum import Enum


class MessagesState(TypedDict, total=False):
    messages: Annotated[List[BaseMessage], add_messages]

    # Metadata
    session_id: str
    attempts: int

    # Error handling
    errors: List[str]

    # Intermediate states
    static_analysis: "StaticAnalysisState"
    reviewed_code: "ReviewedState"
    test_suggestions: "TestGenerationState"
    patch: "PatchState"
    human_feedback: "HumanFeedbackState"

    # Routing flags
    should_generate_tests: bool
    should_generate_patch: bool
    should_apply_feedback: bool
    done: bool

    # Final output
    final_answer: str


class StaticAnalysisState(TypedDict, total=False):
    code_quality: str
    potential_bugs: List[str]
    security_vulnerabilities: List[str]


class ReviewedState(TypedDict, total=False):
    summary: str
    suggestions: List[str]
    architectural_concerns: List[str]


class TestGenerationState(TypedDict, total=False):
    test_cases: List[str]
    edge_cases: List[str]


class PatchState(TypedDict, total=False):
    diff: str
    explanation: str


class HumanFeedbackState(str, Enum):
    WRONG = "this is wrong"
    REGENERATE = "regenerate"
    APPLY_ONLY = "apply only suggestion X"
    DONT_TOUCH = "don’t touch function Y"
