# finval — 自動抓財報與估值 (Python)

用途：輸入股票代號，抓取財報並估算合理價，輸出報告。支援 Yahoo Finance 代號格式（台股：如 `2330.TW`）。

## 安裝
```bash
pip install -r requirements.txt
```

## 用法
CLI：
```bash
python -m src.finval.main --ticker 2330.TW --years 5 --wacc 11 --mos 20
```

Jupyter：開啟 `notebooks/finval.ipynb`，跑所有儲存格。

## 估值方法
- DCF：以自由現金流(FCF)為核心，成長率由近年營收 CAGR 推估；終值以 Gordon Growth。
- 倍數法：取近 3~5 年中位數 PE、PS、PB 等倍數估算。
- 綜合：以加權（預設 DCF 70% + 倍數 30%）合成合理價，並套用安全邊際(MoS)。

## 注意
資料來源以 Yahoo Finance 為主，台股可能偶有缺值。可改接你公司內部或官方 API。
