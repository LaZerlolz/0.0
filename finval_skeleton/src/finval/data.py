import pandas as pd
import numpy as np
import yfinance as yf

def fetch_yf(ticker: str):
    tk = yf.Ticker(ticker)
    info = {}
    try:
        bs = tk.balance_sheet.fillna(0)
        is_ = tk.financials.fillna(0)
        cf = tk.cashflow.fillna(0)
    except Exception:
        bs = pd.DataFrame()
        is_ = pd.DataFrame()
        cf = pd.DataFrame()
    try:
        hist = tk.history(period="10y")
    except Exception:
        hist = pd.DataFrame()
    try:
        info = tk.info or {}
    except Exception:
        info = {}
    return {"bs": bs, "is": is_, "cf": cf, "hist": hist, "info": info}

def extract_core(fin):
    bs, is_, cf, info = fin["bs"], fin["is"], fin["cf"], fin["info"]
    # 取年度欄（yfinance 欄為日期索引，選近年）
    def col_latest(df, n=5):
        if df is None or df.empty:
            return []
        cols = list(df.columns)[:n][::-1]  # 由舊到新
        series = []
        for c in cols:
            series.append(df.get(c, pd.Series(dtype='float')))
        # 轉為 dict list
        return series

    # FCF: operatingCashFlow - capitalExpenditures
    fcfs = []
    if not cf.empty:
        ocf = cf.loc["Total Cash From Operating Activities"].fillna(0) if "Total Cash From Operating Activities" in cf.index else \
              cf.loc["Operating Cash Flow"].fillna(0) if "Operating Cash Flow" in cf.index else None
        capex = cf.loc["Capital Expenditures"].fillna(0) if "Capital Expenditures" in cf.index else None
        if ocf is not None and capex is not None:
            vals = []
            for c in cf.columns[::-1]:
                vals.append(float(ocf.get(c, 0) - capex.get(c, 0)))
            fcfs = vals[:5]

    shares_out = None
    if "sharesOutstanding" in info and info["sharesOutstanding"]:
        shares_out = float(info["sharesOutstanding"])

    cash = float(info.get("totalCash", 0) or 0)
    debt = float(info.get("totalDebt", 0) or 0)

    price = float(info.get("currentPrice") or info.get("regularMarketPrice") or 0)

    # 倍數
    pe = info.get("trailingPE", None)
    ps = info.get("priceToSalesTrailing12Months", None)
    pb = info.get("priceToBook", None)

    return {
        "fcfs": fcfs,
        "shares_out": shares_out,
        "cash": cash,
        "debt": debt,
        "price": price,
        "multiples": {"pe": pe, "ps": ps, "pb": pb},
        "info": info,
    }
