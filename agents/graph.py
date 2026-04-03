from langgraph.graph import StateGraph
from typing import TypedDict

from agents.nodes import classify_node, optimize_node, critic_node, generate_node

class AgentState(TypedDict):
    """
    Represents the state of the agent.
    """
    input: str
    category: str
    optimized_prompt: str
    final_prompt: str
    output: str

def build_graph():
    # Create the graph
    graph_builder = StateGraph(AgentState)

    # Add nodes
    graph_builder.add_node("classify", classify_node)
    graph_builder.add_node("optimize", optimize_node)
    graph_builder.add_node("critic", critic_node)
    graph_builder.add_node("generate", generate_node)
    # Define edges
    graph_builder.set_entry_point('classify')
    graph_builder.add_edge("classify", "optimize")
    graph_builder.add_edge("optimize", "critic")
    graph_builder.add_edge("critic", "generate")
    graph_builder.set_finish_point('generate')

    # Compile the graph
    return graph_builder.compile()