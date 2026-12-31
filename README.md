# SWYNEX Task 2: Analyze sales and margins

Retail profitability practice project. All data is **synthetic**.

## Tools
Python (pandas, openpyxl) to build, Excel formulas in the workbook, LibreOffice to recalculate. Prepared with AI assistance (Claude).

## Files
| File | Role |
|---|---|
| `data/retail-sales-raw.csv` | Original input, unchanged |
| `data/data-dictionary.csv` | Field descriptions |
| `pipeline.py` | Cleaning and KPI rules |
| `sales-margin-analysis.xlsx` | Output: Findings, Template, Clean, Summary, Exclusions |
| `run_checks.py` | Three validation cases |
| `evidence/` | Results, test log, chart |

## Workflow
1. Raw CSV: 525 rows.
2. Remove 25 exact duplicates, 10 invalid dates and 7 missing unit prices: 483 valid rows.
3. Exclude returned orders from sales and cost: 444 sales rows.
4. Group by month, region and category with `SUMIFS` / `COUNTIFS`.

## KPI definitions
- Net sales = sum(quantity x unit_price), non-returned rows
- Gross profit = net sales - sum(quantity x unit_cost)
- Gross margin % = gross profit / net sales (N/A if net sales is zero)
- Return rate = returned valid transactions / all valid transactions

## Run the checks
`python run_checks.py` (needs pandas and openpyxl; run from this folder)

## Findings
- March had the highest net sales (150,400.00) but the lowest gross margin (33.13%).
- February had the highest gross margin (37.13%) and also the highest return rate (11.70%).
- Home was the top category by net sales (190,450.00) and margin (36.02%); Office had the lowest margin (33.91%).
- South had the lowest net sales (142,400.00) and margin (33.57%) of the four regions.
- Overall: net sales 699,180.00, gross profit 244,662.88, margin 34.99%, return rate 8.07% (39 of 483).

## Assumptions and limitations
- Assumption: returned orders are excluded from net sales and cost, and counted in return rate.
- Assumption: exact duplicates, invalid dates and missing unit_price rows are excluded (see Exclusions).
- Assumption: category text is trimmed and title-cased.
- Limitation: synthetic data, January to May only; the effect of excluded rows is not estimated.
- Limitation: month x region x category groups are small, so their margins and return rates can swing widely.

![Monthly chart](evidence/monthly-chart.png)
