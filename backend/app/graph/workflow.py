
from langgraph.graph import StateGraph, START, END

from app.graph.state import ResearchState

from app.graph.nodes import (
    retrieve_documents,
    grade_retrieved_documents,
    build_research_context,
    generate_research_answer,
    rewrite_and_retry,
    decompose_research_query
)


# Decision function
def route_after_grading(state: ResearchState) -> str:
    if state["relevant_documents"]:
        return "continue"

    return "retry"


# Create the graph
builder = StateGraph(ResearchState)


# Register nodes
builder.add_node("decompose", decompose_research_query)
builder.add_node("retrieve", retrieve_documents)
builder.add_node("grade", grade_retrieved_documents)
builder.add_node("rewrite_retry", rewrite_and_retry)
builder.add_node("build_context", build_research_context)
builder.add_node("generate_answer", generate_research_answer)


# Connect the initial nodes
builder.add_edge(START, "decompose")
builder.add_edge("decompose", "retrieve")
builder.add_edge("retrieve", "grade")


# Add conditional routing
builder.add_conditional_edges(
    "grade",
    route_after_grading,
    {
        "continue": "build_context",
        "retry": "rewrite_retry"
    }
)


# Connect retry node
builder.add_edge("rewrite_retry", "build_context")


# Connect remaining nodes
builder.add_edge("build_context", "generate_answer")
builder.add_edge("generate_answer", END)


# Compile the graph
research_graph = builder.compile()

