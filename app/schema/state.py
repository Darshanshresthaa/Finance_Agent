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

    tool_choice: Literal["get_company_information", "get_company_livemarket"] | None = None

    company_request: CompanyRequest = Field(default_factory=CompanyRequest)
    company_details: CompanyDetails = Field(default_factory=CompanyDetails)
    company_market: CompanyMarket = Field(default_factory=CompanyMarket)

    company_report: str = ""
    market_report: str = ""
    
    tools_called: list[str] = Field(
        default_factory=list,
        description="Names of all tools executed during the workflow."
    )
