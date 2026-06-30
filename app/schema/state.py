from typing import Literal, Optional
from pydantic import BaseModel, Field


class CompanyRequest(BaseModel):
    company_name: Optional[str] = Field(
        default=None,
        description="Company name extracted from the user's query.",
    )
    company_code: Optional[str] = Field(
        default=None,
        description="Normalized stock ticker symbol (e.g. AAPL, MSFT, TSLA).",
    )


class CompanyDetails(BaseModel):
    data: dict = Field(
        default_factory=dict,
        description="Complete response returned by the get_company_information tool.",
    )


class CompanyMarket(BaseModel):
    data: dict = Field(
        default_factory=dict,
        description="Complete response returned by the get_company_livemarket tool.",
    )


class State(BaseModel):
    question: str = ""
    answer: str = ""

    decider: Literal["llm", "tools"] | None = None

    # Which tool(s) the classifier decided to call. A list because a single
    # question (e.g. "fundamentals and live price of AAPL") can require both.
    tool_choices: list[Literal["get_company_information", "get_company_livemarket"]] = Field(
        default_factory=list
    )

    company_request: CompanyRequest = Field(default_factory=CompanyRequest)
    company_details: CompanyDetails = Field(default_factory=CompanyDetails)
    company_market: CompanyMarket = Field(default_factory=CompanyMarket)

    company_report: str = ""
    market_report: str = ""
