import argparse
from .utils import normalize_ticker
from .data import fetch_yf, extract_core
from .valuation import dcf_valuation, blend
from .report import ValuationResult, build_markdown

def estimate(ticker: str, years: int = 5, wacc: float = 0.11, tg: float = 0.02, mos: float = 20.0):
    t = normalize_ticker(ticker)
    fin = fetch_yf(t)
    core = extract_core(fin)

    dcf = dcf_valuation(core["fcfs"], core["shares_out"], core["cash"], core["debt"], wacc=wacc, tg=tg)

    # 倍數法：以當前倍數簡易反推（可改為歷史中位數）
    price = core["price"]
    multiple_price = None  # 這裡留白以避免誤導；可擴充以歷史中位數反推

    blended = blend(dcf, multiple_price, w1=0.8)
    mos_price = blended * (1 - mos/100) if blended is not None else None

    res = ValuationResult(dcf_fair=dcf, multiple_fair=multiple_price, blended_fair=blended, mos_price=mos_price, current=price)
    return res

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ticker", required=True, help="股票代號，例如 2330.TW 或 AAPL")
    ap.add_argument("--years", type=int, default=5)
    ap.add_argument("--wacc", type=float, default=11.0)
    ap.add_argument("--tg", type=float, default=2.0)
    ap.add_argument("--mos", type=float, default=20.0, help="安全邊際百分比")
    args = ap.parse_args()

    res = estimate(args.ticker, years=args.years, wacc=args.wacc/100 if args.wacc>1 else args.wacc, tg=args.tg/100 if args.tg>1 else args.tg, mos=args.mos)
    md = build_markdown(args.ticker, res)
    print(md)

if __name__ == "__main__":
    main()
