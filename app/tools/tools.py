import yfinance as yf
from langchain_core.tools import tool


@tool
def get_company_information(company_name: str, company_code: str) -> dict:
    """Get company fundamentals (overview, financials, valuation) for a publicly traded company."""
    ticker = yf.Ticker(company_code)
    return dict(ticker.info)


@tool
def get_company_livemarket(company_name: str, company_code: str) -> dict:
    """Get live/current market data (price, volume, day range) for a publicly traded company."""
    ticker = yf.Ticker(company_code)
    return dict(ticker.fast_info)
