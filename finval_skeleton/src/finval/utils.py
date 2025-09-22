import re

def normalize_ticker(t: str) -> str:
    """
    將台股整數代碼自動轉為 Yahoo 代碼（加 .TW 或 .TWO）。
    若已含交易所尾碼則原樣返回。
    """
    t = t.strip()
    if "." in t:
        return t
    if re.fullmatch(r"\d{4}", t):
        # 以 .TW 為預設；若要區分上櫃可自行傳入 .TWO
        return t + ".TW"
    return t
