# Brand-Clothing Store Staffing Analysis
### Should sp12 be replaced? — Step-by-Step Decision Guide

**Context:** 81-month branded-clothing store in a Bangalore mall.  
**Event:** Sales staff member sp12 just resigned.  
**Objective:** Maximise expected gross margin over the next 6 months.

---

## Gross Margin Formula

$$GM = 50\% \times \text{Sales} - \text{Salary} - \text{Commission}$$

$$GM = 50\% \times \text{Sales} - 3 \times N_{\text{staff}} - 5\% \times \text{Sales}$$

$$\boxed{GM = 45\% \times \text{Sales} - 3 \times N_{\text{staff}}}$$

All figures in **₹ lakhs** (currency units in the data).

---

## Assumptions

| # | Assumption | Rationale |
|---|---|---|
| A1 | New hire productivity during ramp-up = **50%** for 2 months | Typical onboarding curve for branded-retail sales |
| A2 | New hire full-productivity sales ≈ **team average** (conservative case) | Can't guarantee sp12-level talent immediately |
| A3 | Store-level marginal sales per additional staff ≈ **₹5.41L/month** (empirically from data) | Observed difference between 7-staff avg and 8-staff avg |
| A4 | sp12 on 1-month notice continues selling normally during notice period | Standard notice period assumption |
| A5 | Store needs **≥ 6 staff** for operational coverage (peak hours, breaks, illness) | Branded-retail customer service norms in a mall |
| A6 | Seasonal patterns repeat with a 12-month cycle | Standard retail seasonality assumption |

---

## Step 1 — Data Overview

- **81 months** of sales history
- **16 salespeople** tracked (sp1 – sp16); not all active simultaneously
- Store ramped up: sp1–sp3 from month 1, staff added/replaced over time
- **Current team (month 81):** sp8, sp10, sp12, sp13, sp14, sp15, sp16 — **7 people**
- Store sales range: ₹23.1L – ₹151.9L/month; overall avg **₹103.4L**

---

## Step 2 — Salesperson Tenure & Lifetime Performance

| Salesperson | First Month | Last Month | Months Active | Total Sales | Avg/Month |
|---|---|---|---|---|---|
| sp1  | 1  | 66 | 66 | 1,087.87 | 16.48 |
| sp2  | 1  | 30 | 30 | 351.18   | 11.71 |
| sp3  | 1  | 46 | 46 | 899.74   | 19.56 |
| sp4  | 2  | 35 | 34 | 487.72   | 14.34 |
| sp5  | 2  | 20 | 19 | 183.29   | 9.65  |
| sp6  | 3  | 38 | 36 | 500.11   | 13.89 |
| sp7  | 3  | 57 | 55 | 1,166.54 | 21.21 |
| sp8  | 20 | 81 | 62 | 798.50   | 12.88 |
| sp9  | 30 | 76 | 47 | 647.75   | 13.78 |
| sp10 | 35 | 81 | 47 | 772.50   | 16.44 |
| sp11 | 38 | 62 | 25 | 282.95   | 11.32 |
| **sp12** | **46** | **81** | **36** | **557.08** | **15.47** |
| sp13 | 57 | 81 | 25 | 216.39   | 8.66  |
| sp14 | 62 | 81 | 20 | 262.31   | 13.12 |
| sp15 | 66 | 81 | 16 | 115.07   | 7.19  |
| sp16 | 76 | 81 | 6  | 46.79    | 7.80  |

---

## Step 3 — Recent Performance (Months 70–81)

Focusing on the most recent 12 months for forward-looking estimates:

| Salesperson | Months Active | Avg Sales/Month | Total Sales |
|---|---|---|---|
| **sp10** | 12 | **21.34** | 256.07 |
| **sp12** | 12 | **19.50** | 234.02 |
| sp9  | 7  | 18.46 | 129.25 |
| sp8  | 12 | 17.15 | 205.84 |
| sp14 | 12 | 15.34 | 184.03 |
| sp13 | 12 | 10.43 | 125.13 |
| sp15 | 12 | 7.99  | 95.83  |
| sp16 | 6  | 7.80  | 46.79  |

**Monthly headcount:** 7 staff in every month except M76 (8 staff, during a replacement overlap).  
**Store avg sales (recent 12 months):** ₹106.4L/month

---

## Step 4 — sp12 Individual Analysis

```
sp12 avg monthly sales (recent 12 months)  :  ₹19.50 L
sp12 share of store sales                  :  18.3%
sp12 rank among 7 current staff            :  #2

Gross contribution  =  45% × 19.50  =  ₹8.78 L
Salary cost         =                   ₹3.00 L
Net P&L contribution=                   ₹5.78 L  ✓ POSITIVE
```

> **sp12 is profitable as an individual** — her sales far exceed the break-even threshold.  
> The real question is not whether sp12 was worth employing, but whether a **replacement** is worth hiring.

---

## Step 5 — Empirical Evidence: Sales vs Headcount

Analysing all 81 months empirically:

| Headcount | Avg Monthly Store Sales | Months Observed |
|---|---|---|
| 3 | 23.10  | 1 (ramp-up) |
| 5 | 41.59  | 1 (ramp-up) |
| **7** | **104.59** | **70** |
| **8** | **110.00** | **9** |

**Marginal store sales from 7 → 8 staff = ₹5.41L/month**

Break-even sales for an extra hire:
$$\text{Salary} / \text{Net Rate} = 3.0 / 0.45 = \mathbf{₹6.67 L/month}$$

**The 8th staff member generates ₹5.41L vs break-even ₹6.67L → NOT worthwhile on its own.**

This also means going from **6 → 7** staff is similarly marginal. The implied absorption rate (how much sales are transferred between staff when headcount changes) is **~64%** from the data.

Estimated store sales with 6 staff (by symmetry): ₹104.59 − 5.41 = **₹99.18L**, adjusted to recent levels = **₹101.0L/month**.

---

## Step 6 — 6-Month Gross Margin Scenarios

| Month | Scenario A: Replace (avg hire) | | Scenario B: No Replace | | Scenario C: Replace (sp12-calibre hire) | |
|---|---|---|---|---|---|---|
| | Headcount | GM | Headcount | GM | Headcount | GM |
| **M82** (sp12 notice) | 8 | 23.80 | 7 | 23.80 | 8 | 25.19 |
| **M83** (new hire ramp) | 7 | 18.02 | 6 | 27.45 | 7 | 19.41 |
| **M84** | 7 | 21.03 | 6 | 27.45 | 7 | 23.80 |
| **M85** | 7 | 21.03 | 6 | 27.45 | 7 | 23.80 |
| **M86** | 7 | 21.03 | 6 | 27.45 | 7 | 23.80 |
| **M87** | 7 | 21.03 | 6 | 27.45 | 7 | 23.80 |
| **TOTAL** | | **₹125.93L** | | **₹161.06L** | | **₹139.79L** |

### Key Findings
- **Scenario B (no replace)** beats Scenario A by **₹35.1L** over 6 months
- **Scenario B** beats Scenario C (even a sp12-quality hire) by **₹21.3L** over 6 months
- The 7-person overlap month (M82) costs extra salary but provides no GM advantage in any scenario

---

## Step 7 — Sensitivity: What Quality of Hire Breaks Even?

| New Hire Sales/Month | 7-Staff GM/Month | 6-Staff GM/Month | Delta | Decision |
|---|---|---|---|---|
| 5.00  | 17.27 | 27.45 | −10.18 | NO HIRE |
| 9.00  | 19.07 | 27.45 | −8.38  | NO HIRE |
| 13.34 (team avg) | 21.03 | 27.45 | **−6.43** | **NO HIRE** |
| 19.50 (sp12 level) | 23.80 | 27.45 | **−3.65** | **NO HIRE** |
| 25.00 | 26.27 | 27.45 | −1.18  | NO HIRE |
| **27.62** | **27.45** | **27.45** | **0.00** | **BREAK-EVEN** |
| 30.00 | 28.52 | 27.45 | +1.07  | HIRE |

> **A new hire must sell ≥ ₹27.62L/month to justify hiring over running lean with 6 staff.**  
> This is 42% above sp12's level — essentially a superstar salesperson.

---

## Step 8 — Seasonality Analysis

Average sales by seasonal index (month relative to store opening):

```
Season  1 (current):  101.4  ████████████████████
Season  2:             83.9  ████████████████
Season  3:             58.3  ███████████  ← TROUGH
Season  4:            118.1  ███████████████████████
Season  5:            117.5  ███████████████████████
Season  6:             95.8  ███████████████████
Season  7:            122.9  ████████████████████████
Season  8:            110.6  ██████████████████████
Season  9:             65.7  █████████████
Season 10:            126.6  █████████████████████████ ← PEAK
Season 11:            125.4  █████████████████████████
Season 12:            124.2  ████████████████████████
```

**Next 6 months (M82–M87) fall in seasons 10, 11, 12, 1, 2, 3:**
- Seasons 10–12 are peak months ✓
- Seasons 1–3 include a trough (season 3)
- Overall next-6m average: ₹103.3L vs historical avg ₹103.4L → **roughly average**

Seasonality does not change the decision either way.

---

## Step 9 — Optimal Headcount (Marginal Economics)

The empirical data shows:
- **7 → 8 staff** adds ₹5.41L/month in store sales
- Break-even threshold = ₹6.67L/month
- **The 8th staff member costs more in salary than they earn in GM**

By symmetry (linear assumption):
- **6 → 7 staff** also adds ≈ ₹5.41L/month → also below break-even (₹6.67)
- **Your 7-staff rule is sub-optimal on pure economics**
- The economically optimal headcount is **6 staff** (operational minimum), not 7

> **However:** 6 is the economic minimum, not the service minimum. A minimum floor of 5–6 is needed for peak-hour coverage, illness cover, and customer service standards. 7 is only ₹1.26L/month worse than 6 in GM terms (= ₹5.41L × 45% − ₹3.0 = −₹0.57/month per extra person). This is a modest cost for the operational insurance it provides.

---

## Step 10 — Final Recommendation

### 🔴 DO NOT replace sp12 with an average new hire

| Decision | 6-Month GM |
|---|---|
| Replace (avg hire) | ₹125.93L |
| **Do NOT replace** | **₹161.06L** ✓ |
| Replace (sp12-calibre) | ₹139.79L |

### Evidence Summary

1. **sp12 is your #2 performer** (₹19.50L/month avg), solidly profitable individually (+₹5.78L net/month). You should have tried to retain her — but now that she's leaving, the question is about her replacement.

2. **Empirical data is decisive:** adding an 8th staff to your current 7 yields only ₹5.41L incremental sales/month — *below* the ₹6.67L break-even. Going from 6 → 7 staff works by the same logic.

3. **Running with 6 staff** saves ₹3L salary/month while only losing ≈₹5.41L × 45% = ₹2.43L in GM — a net saving of ₹0.57L/month per month beyond notice, or **₹35.1L over 6 months.**

4. **Even a sp12-calibre replacement** doesn't justify hiring because the salary savings of 6 staff are compounding and the ramp-up period destroys value in months 2–3.

5. **Break-even new hire quality = ₹27.62L/month** — 42% above sp12's level. Essentially unreachable.

---

## Recommendations on Your Rules-of-Thumb

### Rule 1: "Keep 7 staff"
**Verdict: Sub-optimal.** The data shows the 7th person earns less in GM than they cost in salary. The correct rule should be:

> *"Maintain a minimum of 6 staff. Only hire a 7th if the candidate demonstrates expected monthly sales ≥ ₹27.6L — well above the current team's best performer."*

### Rule 2: "1-month overlap (8 staff during notice)"
**Verdict: Sensible only if you've decided to hire.** The overlap prevents a coverage gap after the departing person leaves. However:
- If you decide NOT to hire (as recommended here), simply let sp12 work out her notice at normal 7-staff levels. No action needed.
- If you do decide to hire, the overlap is worthwhile — the ₹3L extra salary in month 1 is recovered by the ramp-up revenue the new hire generates.

### Improved Decision Framework

```
When a salesperson resigns:
  1. Compute break-even sales for a new hire:
        Break-even = (6-staff estimated GM − 7-staff base costs) / 0.45
                   ≈ ₹27.6L / month  (at current team size)
  
  2. Can you recruit someone likely to sell ≥ break-even?
     → YES: Hire, use 1-month overlap, accept 2-month ramp.
     → NO (most cases): Run with 6 staff. Do not hire.
  
  3. Review annually: if 6 staff are consistently at >90% utilisation
     (no idle time, customers waiting), revisit headcount.
```

---

## Files

| File | Description |
|---|---|
| [RevI-Test.xlsx](RevI-Test.xlsx) | Raw sales data: 81 months × 16 salespeople |
| [RevI-Test.csv](RevI-Test.csv) | CSV version of the same sample data |
| [analyze.py](analyze.py) | Full Python analysis script (reproducible, step-by-step) |
| [recommend_staffing.py](recommend_staffing.py) | Reusable script for any same-format CSV |
| [README.md](README.md) | This document |

## Part 2: Reusable Python Script for Monthly Use

Use [recommend_staffing.py](recommend_staffing.py) when you upload new monthly CSV data.
It works for your store and for other shop owners with the same CSV format.

### Required CSV Format

- Must contain columns: `Month`, `Sales`
- Salesperson columns must be named like: `sale sp1`, `sale sp2`, ...
- One row per month

Example header:

```csv
Month,Sales,sale sp1,sale sp2,sale sp3,...
```

### Run (Monthly)

```bash
python recommend_staffing.py --input your_monthly_file.csv --resigned-sp sp12
```

### Optional JSON Output (for dashboards/tools)

```bash
python recommend_staffing.py --input your_monthly_file.csv --resigned-sp sp12 --json-out result.json
```

### What the Script Gives You

- A primary recommendation: replace vs do not replace
- 6-month GM comparison across scenarios
- Break-even new-hire sales threshold
- Machine-readable JSON output (optional)

## How to Reproduce

```bash
# Install dependencies
pip install pandas openpyxl numpy

# Run one-off deep analysis (current dataset)
python analyze.py

# Run reusable monthly recommendation (CSV)
python recommend_staffing.py --input RevI-Test.csv --resigned-sp sp12 --json-out output_sp12.json
```

---

*Analysis date: 2026-06-24. Data: RevI-Test.xlsx (81 months). Model: Gross Margin = 45% × Sales − 3 × Headcount.*
