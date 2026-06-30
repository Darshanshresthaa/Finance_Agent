from app.schema.state import State, CompanyRequest, CompanyDetails, CompanyMarket
from app.prompts.prompts import intent_classifier_prompt, report_prompt, live_market_prompt
from app.reports.builders import build_company_summary, build_live_market_summary
from app.tools.tools import get_company_information, get_company_livemarket
from app.model.models import load_mistral_llm

model = load_mistral_llm()

tools_list = [get_company_information, get_company_livemarket]
TOOLS_BY_NAME = {t.name: t for t in tools_list}

llm_with_tool = model.bind_tools(tools_list)


def intent_classifier_node(state: State):
    """Decide whether the question needs a tool call, and if so, which one."""
    chain = intent_classifier_prompt | llm_with_tool
    result = chain.invoke({"question": state.question})

    if not result.tool_calls:
        return {
            "answer": result.content,
            "decider": "llm",
        }

    tool_call = result.tool_calls[0]
    tool_args = tool_call["args"]

    return {
        "decider": "tools",
        "tool_choice": tool_call["name"],
        "company_request": CompanyRequest(
            company_name=tool_args.get("company_name"),
            company_code=tool_args.get("company_code"),
        ),
    }


def route_after_classifier(state: State):
    return state.decider


def tool_node(state: State):
    """Call the tool the classifier already chose, using the already-normalized
    company_request — no second LLM call needed."""
    tool_name = state.tool_choice
    tool = TOOLS_BY_NAME[tool_name]

    output = tool.invoke(
        {
            "company_name": state.company_request.company_name,
            "company_code": state.company_request.company_code,
        }
    )

    if tool_name == "get_company_information":
        return {"company_details": CompanyDetails(data=output)}
    else:
        return {"company_market": CompanyMarket(data=output)}


def route_after_tool(state: State):
    """Send fundamentals to the company report, live data to the market report."""
    if state.tool_choice == "get_company_information":
        return "company_report"
    return "market_report"


def company_report_node(state: State):
    summary = build_company_summary(state.company_details.data)

    chain = report_prompt | model
    response = chain.invoke(
        {
            "question": state.question,
            "company_information": summary,
        }
    )

    return {"company_report": response.content, "answer": response.content}


def live_market_report_node(state: State):
    summary = build_live_market_summary(state.company_market.data)

    chain = live_market_prompt | model
    response = chain.invoke(
        {
            "question": state.question,
            "live_market_information": summary,
        }
    )

    return {"market_report": response.content, "answer": response.content}
