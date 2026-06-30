from app.schema.state import State, CompanyRequest, CompanyDetails, CompanyMarket
from app.prompts.prompts import (
    intent_classifier_prompt,
    report_prompt,
    live_market_prompt,
    summarize_prompt,
)
from app.reports.builders import build_company_summary, build_live_market_summary
from app.tools.tools import get_company_information, get_company_livemarket
from app.model.models import load_mistral_llm

model = load_mistral_llm()

tools_list = [get_company_information, get_company_livemarket]
TOOLS_BY_NAME = {t.name: t for t in tools_list}

llm_with_tool = model.bind_tools(tools_list)


def intent_classifier_node(state: State):
    """Decide whether the question needs tool call(s), and if so, which one(s).
    The model may legitimately request both tools in one turn (e.g. "fundamentals
    and live price of AAPL"), so we keep every tool call it returns."""
    chain = intent_classifier_prompt | llm_with_tool
    result = chain.invoke({"question": state.question})

    if not result.tool_calls:
        return {
            "answer": result.content,
            "decider": "llm",
        }

    # Dedupe while preserving order, in case the model calls the same tool twice.
    tool_names = list(dict.fromkeys(tc["name"] for tc in result.tool_calls))
    first_args = result.tool_calls[0]["args"]

    return {
        "decider": "tools",
        "tool_choices": tool_names,
        "company_request": CompanyRequest(
            company_name=first_args.get("company_name"),
            company_code=first_args.get("company_code"),
        ),
    }


def route_after_classifier(state: State):
    return state.decider


def tool_node(state: State):
    """Call every tool the classifier chose, using the already-normalized
    company_request - no second LLM call needed."""
    company_details = CompanyDetails()
    company_market = CompanyMarket()

    for tool_name in state.tool_choices:
        tool = TOOLS_BY_NAME[tool_name]
        output = tool.invoke(
            {
                "company_name": state.company_request.company_name,
                "company_code": state.company_request.company_code,
            }
        )

        if tool_name == "get_company_information":
            company_details = CompanyDetails(data=output)
        else:
            company_market = CompanyMarket(data=output)

    return {
        "company_details": company_details,
        "company_market": company_market,
    }


def route_after_tool(state: State):
    """Fan out to whichever report node(s) are needed - both, if both tools ran."""
    targets = []
    if "get_company_information" in state.tool_choices:
        targets.append("company_report")
    if "get_company_livemarket" in state.tool_choices:
        targets.append("market_report")
    return targets


def company_report_node(state: State):
    summary = build_company_summary(state.company_details.data)

    chain = report_prompt | model
    response = chain.invoke(
        {
            "question": state.question,
            "company_information": summary,
        }
    )

    return {"company_report": response.content}


def live_market_report_node(state: State):
    summary = build_live_market_summary(state.company_market.data)

    chain = live_market_prompt | model
    response = chain.invoke(
        {
            "question": state.question,
            "live_market_information": summary,
        }
    )

    return {"market_report": response.content}


def summarize_node(state: State):
    """Combine company_report + market_report into one final answer.
    If only one of them ran, that report IS the final answer - no extra LLM call."""
    if state.company_report and state.market_report:
        chain = summarize_prompt | model
        response = chain.invoke(
            {
                "question": state.question,
                "company_report": state.company_report,
                "market_report": state.market_report,
            }
        )
        return {"answer": response.content}

    return {"answer": state.company_report or state.market_report}
