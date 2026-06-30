from langgraph.graph import StateGraph, START, END

from app.schema.state import State
from app.graph.nodes import (
    intent_classifier_node,
    route_after_classifier,
    tool_node,
    route_after_tool,
    company_report_node,
    live_market_report_node,
    summarize_node,
)


def build_graph():
    builder = StateGraph(State)

    builder.add_node("Classifier_Node", intent_classifier_node)
    builder.add_node("Tool_Node", tool_node)
    builder.add_node("Company_Report_Node", company_report_node)
    builder.add_node("Market_Report_Node", live_market_report_node)
    builder.add_node("Summarize_Node", summarize_node)

    builder.add_edge(START, "Classifier_Node")

    builder.add_conditional_edges(
        "Classifier_Node",
        route_after_classifier,
        {
            "tools": "Tool_Node",
            "llm": END,
        },
    )

    builder.add_conditional_edges(
        "Tool_Node",
        route_after_tool,
        {
            "company_report": "Company_Report_Node",
            "market_report": "Market_Report_Node",
        },
    )

    # Both report nodes converge here. LangGraph waits for every active
    # branch to finish before running a shared downstream node, so when
    # both tools ran, Summarize_Node only fires once both reports are ready.
    builder.add_edge("Company_Report_Node", "Summarize_Node")
    builder.add_edge("Market_Report_Node", "Summarize_Node")
    builder.add_edge("Summarize_Node", END)

    return builder.compile()


graph = build_graph()
