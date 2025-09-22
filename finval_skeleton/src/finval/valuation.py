import numpy as np

def cagr(first, last, years):
    if first is None or last is None or years <= 0:
        return None
    try:
        return (last / first) ** (1/years) - 1
    except Exception:
        return None

def dcf_valuation(fcfs, shares_out, cash=0.0, debt=0.0, wacc=0.11, tg=0.02):
    """
    fcfs: list of recent annual FCF, 最靠近現在的值放最後一個。
    shares_out: 流通在外股數（同貨幣單位下將企業價值換成每股）
    cash, debt: 現金與總負債
    wacc: 折現率
    tg: 終值長期成長
    回傳每股內在價值（float），若資料不足則回傳 None。
    """
    if not fcfs or shares_out is None or shares_out <= 0:
        return None
    # 使用最後一年的 FCF 為 base，推算未來 5 年以線性收斂到較保守的成長
    n = 5
    last_fcf = fcfs[-1]
    # 用歷史 fcf 的 CAGR 估成長
    hist_growth = None
    if len(fcfs) >= 3 and fcfs[0] > 0 and fcfs[-1] > 0:
        hist_growth = (fcfs[-1]/fcfs[0])**(1/(len(fcfs)-1)) - 1
    g_start = hist_growth if hist_growth is not None else 0.05
    g_end = max(tg, min(g_start, 0.10)) * 0.6  # 收斂到較保守值
    # 年度成長序列
    growths = np.linspace(g_start, g_end, n)
    proj = []
    cur = last_fcf
    for g in growths:
        cur = cur * (1+g)
        proj.append(cur)
    # 折現
    disc = [(p / ((1+wacc)**(i+1))) for i, p in enumerate(proj)]
    # 終值
    tv = proj[-1] * (1+tg) / (wacc - tg)
    tv_disc = tv / ((1+wacc)**n)
    ev = sum(disc) + tv_disc
    eq_v = ev + cash - debt
    return eq_v / shares_out

def blend(f1, f2, w1=0.7):
    if f1 is None and f2 is None:
        return None
    if f1 is None:
        return f2
    if f2 is None:
        return f1
    return w1*f1 + (1-w1)*f2
