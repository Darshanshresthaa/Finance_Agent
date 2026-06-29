import yfinance as yf


def get_company_information(company_symbol:str):
    ticker = yf.Ticker(company_symbol)

    return dict(ticker.info)
    