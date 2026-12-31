"""Run the three validation cases and write evidence. Usage: python run_checks.py"""
import io, pandas as pd, openpyxl
from pipeline import clean, kpis

HEAD = "order_id,date,region,category,quantity,unit_price,unit_cost,returned\n"
read = lambda rows: pd.read_csv(io.StringIO(HEAD + rows))
results, log = [], []

def check(tid, case, expected, observed, evidence):
    ok = "PASS" if expected == observed else "FAIL"
    results.append([tid, case, expected, observed, ok, evidence])
    log.append(f"{tid} {case}: {ok}\n  expected: {expected}\n  observed: {observed}\n  evidence: {evidence}\n")

# T01: full supplied file, workbook totals against an independent pandas calculation
valid, excluded = clean(pd.read_csv("data/retail-sales-raw.csv"))
k = kpis(valid)
ws = openpyxl.load_workbook("sales-margin-analysis.xlsx", data_only=True)["Template"]
rows = [r for r in ws.iter_rows(min_row=4, values_only=True) if r[0]]
check("T01", "Normal input",
      f"net_sales={k['net_sales']:.2f}; gross_profit={k['gross_profit']:.2f}",
      f"net_sales={sum(r[3] for r in rows):.2f}; gross_profit={sum(r[4] for r in rows):.2f}",
      "Expected: pipeline.py on the raw CSV. Observed: sum of Template columns D and E.")

# T02: synthetic row with no unit_price, so nothing valid remains
v, x = clean(read("SYN-1,2026-01-01,North,Home,2,,50,0\n"))
r = kpis(v)
check("T02", "Missing or empty input",
      "valid=0; reason=missing unit_price; margin=N/A",
      f"valid={len(v)}; reason={x['reason'].iloc[0]}; margin={r['margin_pct']}",
      "Synthetic one-row input in run_checks.py.")

# T03: synthetic rows, one good and one with an invalid date
v, x = clean(read("SYN-2,2026-01-01,North,Home,2,100,60,0\nSYN-3,invalid-date,North,Home,9,100,60,0\n"))
r = kpis(v)
check("T03", "Constraint violation",
      "valid=1; reason=invalid date; net_sales=200.00",
      f"valid={len(v)}; reason={x['reason'].iloc[0]}; net_sales={r['net_sales']:.2f}",
      "Synthetic two-row input in run_checks.py.")

cols = ["test_id", "test_case", "expected", "observed", "pass_fail", "evidence"]
pd.DataFrame(results, columns=cols).to_csv("evidence/validation-results.csv", index=False)
open("evidence/test-log.txt", "w").write("\n".join(log))
print("\n".join(log))
