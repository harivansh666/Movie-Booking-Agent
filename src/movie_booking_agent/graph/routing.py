from movie_booking_agent.schemas.common import PaymentStatus
from collections.abc import Callable
from langgraph.graph import END
from movie_booking_agent.graph.state import MovieBookingState
from typing import cast, Any
from langgraph.prebuilt import tools_condition


AGENT_NODES: frozenset[str]= frozenset(
    {"movie_agent", "showtime_agent", "seat_agent", "booking_agent"}
)

# Leading underscore (_) indicates this is an internal helper function, intended for use within this module, not as a public API.
def _has_pending_tool_calls(state: MovieBookingState) -> bool :
    return tools_condition(cast(dict[str, Any], state)) == "tools"


# tools_condition da use decide krne ke liyea hota hai ke ai Agent ko tool execute karne chahiye ya uska response final hai. 

def root_after_supervisor(state: MovieBookingState):
    if state['fatal_error']:
        return END
    next_agent = state.get('next_agent')
    if next_agent in AGENT_NODES:
        return next_agent
    return END

def make_route_after_agent(tools_node: str) -> Callable[[MovieBookingState]]:
    """Used LangGraph's standard tools_condition, then return to the supervisor."""

    def route(state: MovieBookingState) -> str:
        if state['fatal_error']:
            return END
        return tools_node if _has_pending_tool_calls(state) else "supervisor"

    return route

def route_after_booking_agent(state: MovieBookingState)-> str:
    if state['fatal_error']: 
       return END
    if _has_pending_tool_calls(state):
        return "booking_tools"
    if state['approval_status'] == "requested":
        return "approval"
    return "supervisor"

def route_after_payment(state: MovieBookingState)-> str:
    payment = state.get('payment') or {}
    if payment.get("status") == PaymentStatus.SUCCEEDED.value:
        return "finalize_booking"
    return END