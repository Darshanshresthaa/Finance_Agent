def build_company_summary(data: dict) -> str:
    """Render company fundamentals (from get_company_information) into a text block."""
    return f"""
Company Name: {data.get('longName')}
Ticker: {data.get('symbol')}
Industry: {data.get('industry')}
Sector: {data.get('sector')}
Country: {data.get('country')}
Website: {data.get('website')}

Business Summary:
{data.get('longBusinessSummary')}

Current Price: {data.get('currentPrice')}
Market Cap: {data.get('marketCap')}
52 Week Range: {data.get('fiftyTwoWeekRange')}

P/E Ratio: {data.get('trailingPE')}
Forward P/E: {data.get('forwardPE')}
PEG Ratio: {data.get('pegRatio')}

Revenue: {data.get('totalRevenue')}
Net Income: {data.get('netIncomeToCommon')}
Free Cash Flow: {data.get('freeCashflow')}

Revenue Growth: {data.get('revenueGrowth')}
Earnings Growth: {data.get('earningsGrowth')}

Operating Margin: {data.get('operatingMargins')}
Profit Margin: {data.get('profitMargins')}

Return on Equity: {data.get('returnOnEquity')}
Return on Assets: {data.get('returnOnAssets')}

Dividend Yield: {data.get('dividendYield')}

Analyst Rating: {data.get('averageAnalystRating')}
Target Mean Price: {data.get('targetMeanPrice')}
"""


def build_live_market_summary(data: dict) -> str:
    """Render live market data (from get_company_livemarket / ticker.fast_info) into a text block."""
    return f"""
=== LIVE MARKET DATA ===

Company Information
-------------------
Currency: {data.get("currency")}
Exchange: {data.get("exchange")}
Quote Type: {data.get("quoteType")}
Timezone: {data.get("timezone")}

Current Trading
---------------
Current Price: {data.get("lastPrice")}
Open Price: {data.get("open")}
Previous Close: {data.get("previousClose")}
Regular Market Previous Close: {data.get("regularMarketPreviousClose")}

Today's Performance
-------------------
Day High: {data.get("dayHigh")}
Day Low: {data.get("dayLow")}

52-Week Performance
-------------------
52 Week High: {data.get("yearHigh")}
52 Week Low: {data.get("yearLow")}
1 Year Return: {data.get("yearChange")}

Trend Indicators
----------------
50-Day Moving Average: {data.get("fiftyDayAverage")}
200-Day Moving Average: {data.get("twoHundredDayAverage")}

Volume
------
Current Volume: {data.get("lastVolume")}
10-Day Average Volume: {data.get("tenDayAverageVolume")}
3-Month Average Volume: {data.get("threeMonthAverageVolume")}

Market Statistics
-----------------
Market Capitalization: {data.get("marketCap")}
Shares Outstanding: {data.get("shares")}
"""
