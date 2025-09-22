from dataclasses import dataclass
from typing import Optional

@dataclass
class ValuationResult:
    dcf_fair: Optional[float]
    multiple_fair: Optional[float]
    blended_fair: Optional[float]
    mos_price: Optional[float]
    current: Optional[float]

def build_markdown(ticker: str, res: ValuationResult) -> str:
    md = [f"# {ticker} 估值報告"]
    md.append("")
    md.append("| 指標 | 價格 |")
    md.append("|---|---:|")
    md.append(f"| 目前股價 | {fmt(res.current)} |")
    md.append(f"| DCF 合理價 | {fmt(res.dcf_fair)} |")
    md.append(f"| 倍數法合理價 | {fmt(res.multiple_fair)} |")
    md.append(f"| 綜合合理價 | {fmt(res.blended_fair)} |")
    md.append(f"| 安全邊際後目標價 | {fmt(res.mos_price)} |")
    md.append("")
    md.append("_此結果僅供教學，不構成投資建議_")
    return "\n".join(md)

def fmt(x):
    return "—" if x is None else f"{x:,.2f}"
