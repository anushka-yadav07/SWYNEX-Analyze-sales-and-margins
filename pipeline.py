"""Cleaning and KPI rules for the Retail profitability practice data (synthetic)."""
import pandas as pd

def clean(raw):
    """Return (valid_rows, excluded_rows with a reason)."""
    d = raw.copy()
    d["source_row"] = range(2, len(d) + 2)  # row number in the CSV
    d["category"] = d["category"].astype(str).str.strip().str.title()
    reason = pd.Series("", index=d.index)
    reason[d.duplicated(subset=list(raw.columns))] = "exact duplicate"
    bad_date = pd.to_datetime(d["date"], format="%Y-%m-%d", errors="coerce").isna()
    reason[(reason == "") & bad_date] = "invalid date"
    reason[(reason == "") & d["unit_price"].isna()] = "missing unit_price"
    excluded = d[reason != ""].assign(reason=reason[reason != ""])
    return d[reason == ""].copy(), excluded

def kpis(valid):
    sold = valid[valid["returned"] == 0]
    net = float((sold["quantity"] * sold["unit_price"]).sum())
    cost = float((sold["quantity"] * sold["unit_cost"]).sum())
    return {
        "net_sales": round(net, 2),
        "gross_profit": round(net - cost, 2),
        "margin_pct": (net - cost) / net if net else "N/A",
        "return_rate": float(valid["returned"].mean()) if len(valid) else "N/A",
    }
