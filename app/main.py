from app.graph.builder import build_graph

graph = build_graph()

def run_finance_agent(question: str):
    """
    Runs the LangGraph finance pipeline and returns final result.
    """

    initial_state = {
        "question": question
    }

    result = graph.invoke(initial_state)

    return {
        "answer": result.get("answer", ""),
        "company_report": result.get("company_report", ""),
        "market_report": result.get("market_report", ""),
        "tools_called": result.get("tools_called", []),
    }