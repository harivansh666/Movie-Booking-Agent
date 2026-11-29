from langchain_core.messages import AnyMessage
from typing import TypedDict, Annotated, Any, Literal
from langgraph.graph.message import add_messages

ApprovalStatus = Literal["requested", "approved", "rejected"]

class MovieBookingState(TypedDict, total=False):


    messages: Annotated[list[AnyMessage], add_messages]
    user_id: str

    selected_movie_id: str | None
    selected_show_id: str | None
    selected_seats: list[str]

    # JSON-safe copies so the in-memory checkpointer never needs custom types
    quote: dict[str, Any] | None
    payment: dict[str, Any] | None
    approval_status: ApprovalStatus | None

    last_booking_id: str | None
    active_agent: str | None
    next_agent: str | None
    step_count: int | None
    fatal_error: bool