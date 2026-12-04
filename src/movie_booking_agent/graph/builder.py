from movie_booking_agent.graph.state import MovieBookingState
from langgraph.graph import StateGraph
from langchain_core.utils.mustache import grab_literal
from movie_booking_agent.graph import state
from langchain_core.language_models import BaseChatModel
from movie_booking_agent.config.llm import get_llm
from movie_booking_agent.graph.dependencies import AppDependencies, build_dependencies


def build_graph(deps:AppDependencies | None = None, llm: BaseChatModel | None = None):
    dependencies = deps or build_dependencies()
    model = llm or get_llm()

    workflow = StateGraph(MovieBookingState)
    workflow.add_node("supervisor", make_supervisor_node(model, dependencies))
    
