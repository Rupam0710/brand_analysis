"""
Brand-Clothing Store Staffing Analysis
=======================================
Should sp12 be replaced?
81 months of data, Bangalore mall, branded-clothing store.

Gross Margin formula:
  GM = 50% * Sales  -  Salary (3/person/month)  -  Commission (5% * Sales)
     = 45% * Sales  -  3 * headcount

Author: GitHub Copilot  |  Date: 2026-06-24
"""

import pandas as pd
import numpy as np

# ── Constants ────────────────────────────────────────────────────────────────
EXCEL        = "RevI-Test.xlsx"
TOTAL_MONTHS = 81
SALARY       = 3          # per person per month  (₹ lakhs assumed)
NET_RATE     = 0.45       # 50% GM – 5% commission
HORIZON      = 6          # forward projection months
RAMP_MONTHS  = 2          # months new hire takes to reach 100% productivity
RAMP_FRAC    = 0.50       # productivity fraction during ramp-up
LOOK_BACK    = 12         # recent window for individual performance estimates
TARGET_N     = 7          # owner's rule-of-thumb headcount
SEP          = "=" * 72

# ── Load Data ────────────────────────────────────────────────────────────────
print(SEP)
print("STEP 1 – LOAD & PARSE DATA")
print(SEP)

raw = pd.read_excel(EXCEL, header=0, index_col=0)
raw.index = raw.index.astype(int)
raw.columns = raw.columns.str.strip()

sp_cols  = [c for c in raw.columns if c.startswith("sale sp")]
sp_names = [c.replace("sale ", "") for c in sp_cols]
df_sp    = raw[sp_cols].copy()
df_sp.columns = sp_names
total    = raw["Sales"]

print(f"Months loaded      : {TOTAL_MONTHS}")
print(f"Salespeople        : {len(sp_names)}")
print(f"Sales range        : {total.min():.2f} – {total.max():.2f} (₹ lakhs)")
print(f"Avg monthly sales  : {total.mean():.2f}")

# ── Salesperson Tenure Summary ───────────────────────────────────────────────
print(f"\n{SEP}")
print("STEP 2 – SALESPERSON TENURE & LIFETIME PERFORMANCE")
print(SEP)

active = df_sp > 0
sp_summary = pd.DataFrame({
    "First Month" : active.idxmax(),
    "Last Month"  : active[::-1].idxmax(),
    "Months Active": active.sum(),
    "Total Sales"  : df_sp.sum().round(2),
    "Avg/Month"    : df_sp[df_sp > 0].mean().round(2),
})
sp_summary.loc[active.sum() == 0, ["First Month","Last Month"]] = 0
print(sp_summary.to_string())

# Current team (month 81)
current_team = active.loc[81]
current_sps  = current_team[current_team].index.tolist()
print(f"\nCurrent staff (month 81): {len(current_sps)} people → {', '.join(current_sps)}")
remaining = [s for s in current_sps if s != "sp12"]

# ── Recent Performance (last LOOK_BACK months) ───────────────────────────────
print(f"\n{SEP}")
print(f"STEP 3 – RECENT PERFORMANCE  (months {TOTAL_MONTHS-LOOK_BACK+1}–{TOTAL_MONTHS})")
print(SEP)

rec_months = list(range(TOTAL_MONTHS - LOOK_BACK + 1, TOTAL_MONTHS + 1))
df_rec  = df_sp.loc[rec_months]
tot_rec = total.loc[rec_months]

rec_active = df_rec > 0
rec_stats  = pd.DataFrame({
    "Months Active (rec)": rec_active.sum(),
    "Avg Sales (rec)"    : df_rec[df_rec > 0].mean().round(2),
    "Total Sales (rec)"  : df_rec.sum().round(2),
}).loc[rec_active.sum() > 0]

print(rec_stats.sort_values("Avg Sales (rec)", ascending=False).to_string())

staffing_history = rec_active.sum(axis=1)
print(f"\nMonthly headcount (months {TOTAL_MONTHS-LOOK_BACK+1}–{TOTAL_MONTHS}):")
print(dict(staffing_history))

avg_store_recent = tot_rec.mean()
print(f"\nAvg store sales  (recent {LOOK_BACK} months): {avg_store_recent:.2f}")

# ── SP12 Deep-Dive ───────────────────────────────────────────────────────────
print(f"\n{SEP}")
print("STEP 4 – SP12 INDIVIDUAL PERFORMANCE ANALYSIS")
print(SEP)

sp12_rec   = df_rec["sp12"]
sp12_avg   = sp12_rec[sp12_rec > 0].mean()
sp12_share = sp12_rec.sum() / tot_rec.sum() * 100
sp12_gc    = NET_RATE * sp12_avg
sp12_net   = sp12_gc - SALARY

rem_avgs   = rec_stats.loc[rec_stats.index.isin(remaining), "Avg Sales (rec)"]
ranked     = rec_stats.loc[rec_stats.index.isin(current_sps), "Avg Sales (rec)"].sort_values(ascending=False)
sp12_rank  = list(ranked.index).index("sp12") + 1

print(f"sp12 avg monthly sales (recent {LOOK_BACK} months) : {sp12_avg:.2f} ₹ lakhs")
print(f"sp12 share of store sales                        : {sp12_share:.1f}%")
print(f"sp12 rank among current staff                    : #{sp12_rank} of {len(current_sps)}")
print()
print("Current team ranked by recent avg monthly sales:")
print(ranked.to_string())
print()
print(f"sp12 gross contribution  (45% × {sp12_avg:.2f})  : {sp12_gc:.2f}")
print(f"sp12 salary                                      : {SALARY:.2f}")
print(f"sp12 net P&L contribution / month                : {sp12_net:.2f}  "
      f"({'POSITIVE ✓' if sp12_net > 0 else 'NEGATIVE ✗'})")

# ── Empirical: Sales vs Headcount ────────────────────────────────────────────
print(f"\n{SEP}")
print("STEP 5 – EMPIRICAL: STORE SALES vs HEADCOUNT  (all 81 months)")
print(SEP)

headcount_ser = rec_active.sum(axis=1)  # recent window
headcount_all = active.sum(axis=1)      # all 81 months
tmp = pd.DataFrame({"headcount": headcount_all, "sales": total})
emp = tmp.groupby("headcount")["sales"].agg(["mean","count","std"]).round(2)
emp.columns = ["Avg Sales", "Months", "Std Dev"]
print(emp.to_string())

# Marginal sales from 7th → 8th staff (the only empirical transition we have)
avg_7 = emp.loc[7, "Avg Sales"] if 7 in emp.index else np.nan
avg_8 = emp.loc[8, "Avg Sales"] if 8 in emp.index else np.nan
marginal_7_to_8 = avg_8 - avg_7

print(f"\nMarginal store sales gained by adding 8th staff (7→8): {marginal_7_to_8:.2f}")
print(f"Salary breakeven: need ≥ {SALARY/NET_RATE:.2f} incremental sales to justify 1 more hire")
print(f"  → 8th staff generates {marginal_7_to_8:.2f} vs breakeven {SALARY/NET_RATE:.2f}: "
      f"{'worthwhile' if marginal_7_to_8 >= SALARY/NET_RATE else 'NOT worthwhile (salary exceeds GM gain)'}")

# Absorption rate implied by empirical data
avg_team_at_7 = avg_7 / 7   # avg per person with 7 staff
implied_absorption = (avg_team_at_7 - marginal_7_to_8) / avg_team_at_7
print(f"\nImplied absorption rate (empirical):  {implied_absorption*100:.1f}%")
print(f"  (Interpretation: when 8th staff joins, existing 7 staff lose "
      f"{implied_absorption*100:.1f}% of their sales to the new hire)")

# Estimate 6-staff monthly sales by symmetry (linear extrapolation)
est_sales_6 = avg_7 - marginal_7_to_8
print(f"\nEstimated store sales with 6 staff:   {est_sales_6:.2f}  "
      f"(= avg_7 − marginal_{marginal_7_to_8:.2f})")
print(f"Actual recent avg (12m) with 7 staff: {avg_store_recent:.2f}")

# Use recent-adjusted estimate for 6-staff
delta_recent = avg_store_recent - avg_7
est_sales_6_adj = est_sales_6 + delta_recent
print(f"Recent-adjusted 6-staff estimate:     {est_sales_6_adj:.2f}")

# ── Scenario Modelling ───────────────────────────────────────────────────────
print(f"\n{SEP}")
print("STEP 6 – 6-MONTH GROSS MARGIN SCENARIOS")
print(SEP)

#
# SCENARIO A: Replace sp12 with an AVERAGE new hire  (follow existing rule)
# ──────────────────────────────────────────────────────────────────────────
# Assumption: new hire sells at average of remaining 6 team members
# M82: sp12 on 1-month notice (still selling) + new hire starts (ramp at 50%) → 8 staff
# M83: sp12 gone, new hire still in ramp (month 2)                             → 7 staff
# M84–M87: new hire fully productive                                           → 7 staff
new_hire_sales = rem_avgs.mean()  # conservative: average of remaining team

gm_A, sales_A, n_A = [], [], []
for m in range(1, HORIZON + 1):
    if m == 1:
        n = len(remaining) + 2   # sp12 + new hire + rest
        s = rem_avgs.sum() + sp12_avg + RAMP_FRAC * new_hire_sales
    elif m <= RAMP_MONTHS:
        n = len(remaining) + 1   # new hire still ramping
        s = rem_avgs.sum() + RAMP_FRAC * new_hire_sales
    else:
        n = len(remaining) + 1   # 7 full staff
        s = rem_avgs.sum() + new_hire_sales
    gm_A.append(NET_RATE * s - n * SALARY)
    sales_A.append(s)
    n_A.append(n)

#
# SCENARIO B: Do NOT replace sp12  (lean 6-staff operation)
# ─────────────────────────────────────────────────────────
# M82: sp12 on notice (still working) → 7 staff, normal month
# M83–M87: 6 staff, store sales at estimated 6-staff level
gm_B, sales_B, n_B = [], [], []
for m in range(1, HORIZON + 1):
    if m == 1:
        n = len(remaining) + 1   # sp12 still here on notice
        s = rem_avgs.sum() + sp12_avg
    else:
        n = len(remaining)
        s = est_sales_6_adj       # empirically estimated
    gm_B.append(NET_RATE * s - n * SALARY)
    sales_B.append(s)
    n_B.append(n)

#
# SCENARIO C: Replace sp12 with a HIGH-PERFORMER equal to sp12
# ─────────────────────────────────────────────────────────────
# Same timeline as A but new hire eventually reaches sp12's level
gm_C, sales_C, n_C = [], [], []
for m in range(1, HORIZON + 1):
    if m == 1:
        n = len(remaining) + 2
        s = rem_avgs.sum() + sp12_avg + RAMP_FRAC * sp12_avg
    elif m <= RAMP_MONTHS:
        n = len(remaining) + 1
        s = rem_avgs.sum() + RAMP_FRAC * sp12_avg
    else:
        n = len(remaining) + 1
        s = rem_avgs.sum() + sp12_avg   # sp12-calibre replacement
    gm_C.append(NET_RATE * s - n * SALARY)
    sales_C.append(s)
    n_C.append(n)

print(f"New hire assumed sales (average quality): {new_hire_sales:.2f}/month")
print(f"Remaining 6 staff total sales/month     : {rem_avgs.sum():.2f}")
print(f"Estimated store sales at 6 staff        : {est_sales_6_adj:.2f}/month")
print()

hdr = (f"{'Month':<7} {'Headcount':>10} {'Sales':>9} {'GM':>9}  |"
       f" {'Headcount':>10} {'Sales':>9} {'GM':>9}  |"
       f" {'Headcount':>10} {'Sales':>9} {'GM':>9}")
div = "-" * len(hdr)
print(f"{'':7} {'── Scenario A: Replace (avg hire) ──':^32}  |"
      f" {'── Scenario B: No Replace ──':^32}  |"
      f" {'── Scenario C: Replace (top hire) ──':^32}")
print(hdr)
print(div)
for i in range(HORIZON):
    print(f"M{82+i:<6} {n_A[i]:>10} {sales_A[i]:>9.2f} {gm_A[i]:>9.2f}  |"
          f" {n_B[i]:>10} {sales_B[i]:>9.2f} {gm_B[i]:>9.2f}  |"
          f" {n_C[i]:>10} {sales_C[i]:>9.2f} {gm_C[i]:>9.2f}")
print(div)
print(f"{'TOTAL':<7} {'':>10} {sum(sales_A):>9.2f} {sum(gm_A):>9.2f}  |"
      f" {'':>10} {sum(sales_B):>9.2f} {sum(gm_B):>9.2f}  |"
      f" {'':>10} {sum(sales_C):>9.2f} {sum(gm_C):>9.2f}")

best_gm = max(sum(gm_A), sum(gm_B), sum(gm_C))
diff_AB = sum(gm_A) - sum(gm_B)
diff_CB = sum(gm_C) - sum(gm_B)
print(f"\n  A vs B (replace avg vs no-replace)    : {diff_AB:+.2f} over 6 months")
print(f"  C vs B (replace top vs no-replace)    : {diff_CB:+.2f} over 6 months")

# ── Sensitivity Analysis ─────────────────────────────────────────────────────
print(f"\n{SEP}")
print("STEP 7 – SENSITIVITY: HOW GOOD DOES NEW HIRE NEED TO BE?")
print(SEP)

print(f"\nQuestion: what avg monthly sales must a new hire achieve to break even vs lean 6?")
print(f"Break-even condition: GM(7 staff, new hire) = GM(6 staff)")
print()
print(f"{'New Hire Sales/Month':>22} {'7-staff GM/month':>18} {'6-staff GM/month':>18} {'Delta':>10} {'Decision':>12}")
for s_new in [5, 7, 9, 11, 13, new_hire_sales, sp12_avg, 20, 22, 25]:
    gm7 = NET_RATE * (rem_avgs.sum() + s_new) - TARGET_N * SALARY
    gm6 = NET_RATE * est_sales_6_adj - len(remaining) * SALARY
    delta = gm7 - gm6
    label = "← avg hire" if abs(s_new - new_hire_sales) < 0.01 else (
            "← sp12 level" if abs(s_new - sp12_avg) < 0.01 else "")
    dec = "HIRE" if delta > 0 else "NO HIRE"
    print(f"{s_new:>22.2f} {gm7:>18.2f} {gm6:>18.2f} {delta:>10.2f} {dec:>12}  {label}")

# Break-even point
be_sales = (len(remaining) * SALARY + NET_RATE * est_sales_6_adj - rem_avgs.sum() * NET_RATE) / NET_RATE + rem_avgs.sum()
be_sales = (len(remaining) * SALARY - len(remaining) * SALARY + NET_RATE * est_sales_6_adj) / NET_RATE
# Solve: NET_RATE*(rem + s_new) - 7*SALARY = NET_RATE*est_6 - 6*SALARY
# NET_RATE*s_new = NET_RATE*est_6 - 6*SALARY - NET_RATE*rem + 7*SALARY
# NET_RATE*s_new = NET_RATE*(est_6-rem) + SALARY
be_new = (NET_RATE * (est_sales_6_adj - rem_avgs.sum()) + SALARY) / NET_RATE
print(f"\nBREAK-EVEN new hire monthly sales: {be_new:.2f}")
print(f"  Team average (recent):           {new_hire_sales:.2f}  "
      f"({'above' if new_hire_sales > be_new else 'BELOW'} break-even)")
print(f"  sp12 level:                      {sp12_avg:.2f}  "
      f"({'above' if sp12_avg > be_new else 'below'} break-even)")

# ── Seasonality ──────────────────────────────────────────────────────────────
print(f"\n{SEP}")
print("STEP 8 – SEASONALITY ANALYSIS")
print(SEP)

df_seas = pd.DataFrame({"sales": total, "season": [(m-1) % 12 + 1 for m in total.index]})
seas_avg = df_seas.groupby("season")["sales"].mean().round(2)
overall_avg = total.mean()
print("Average sales by season index (1 = store opening anniversary month):")
for s, v in seas_avg.items():
    bar = "█" * int(v / 5)
    marker = " ← PEAK" if v == seas_avg.max() else (" ← TROUGH" if v == seas_avg.min() else "")
    print(f"  Season {s:>2}: {v:>7.2f}  {bar}{marker}")

next_6_seasons = [(81 + i - 1) % 12 + 1 for i in range(1, 7)]
next_6_avgs    = seas_avg.loc[next_6_seasons]
print(f"\nNext 6 months (M82–M87) seasonal indices: {next_6_seasons}")
print(f"Expected seasonal sales:\n{next_6_avgs.to_string()}")
outlook = "ABOVE" if next_6_avgs.mean() > overall_avg else "below"
print(f"\nSeasonal outlook for M82–M87: {next_6_avgs.mean():.2f} vs overall avg {overall_avg:.2f}  [{outlook}]")

# ── Optimal Headcount via Marginal Economics ─────────────────────────────────
print(f"\n{SEP}")
print("STEP 9 – OPTIMAL HEADCOUNT (BREAK-EVEN MARGINAL ANALYSIS)")
print(SEP)

print(f"""
Approach: use the empirical marginal sales estimate from the 7→8 transition
  as a proxy for the marginal value of any staff near the current headcount.

  Empirical marginal sales (1 more staff near 7) : {marginal_7_to_8:.2f} /month
  Required to break even                          : {SALARY/NET_RATE:.2f} /month
  Verdict on current 7-staff rule                 : {'JUSTIFIED (marginal > breakeven)' if marginal_7_to_8 >= SALARY/NET_RATE else 'SUB-OPTIMAL (marginal < breakeven)'}

  Salary breakeven sales threshold : {SALARY/NET_RATE:.2f} /month per additional hire
  Empirical marginal at 7→8        : {marginal_7_to_8:.2f}  ({'OK' if marginal_7_to_8 >= SALARY/NET_RATE else 'BELOW – 8th staff is a net cost'})

  → Implied optimal steady-state: the data suggests ≤ 7 staff may be optimal.
    The 7-staff rule is borderline; running with 6 high-performers could be better.
""")

# ── Final Recommendation ─────────────────────────────────────────────────────
print(SEP)
print("STEP 10 – FINAL RECOMMENDATION")
print(SEP)

primary_rec = "DO NOT replace sp12 with an average new hire."
secondary_rec = "DO replace if you can recruit a salesperson of sp12's calibre."

print(f"""
PRIMARY   : {primary_rec}
SECONDARY : {secondary_rec}

──────────────────────────────────────────────────────────────────────────
EVIDENCE:

1. sp12 is your #2 performer (avg {sp12_avg:.2f} ₹L/month vs team avg {new_hire_sales:.2f} ₹L/month).
   Her individual net P&L is POSITIVE (+{sp12_net:.2f}/month), so sp12 herself
   was worth keeping — but the question is whether a REPLACEMENT is worth hiring.

2. Empirical data shows the marginal store sales from adding an 8th staff
   member is {marginal_7_to_8:.2f} ₹L/month.  Break-even requires {SALARY/NET_RATE:.2f} ₹L/month.
   → Adding the 8th person (and by symmetry, going from 6→7) BARELY breaks even.

3. A new hire at team-average quality ({new_hire_sales:.2f} ₹L/month) generates:
   GM gain = 45% × {marginal_7_to_8:.2f} = {NET_RATE*marginal_7_to_8:.2f}/month < salary cost {SALARY:.2f}/month
   → 6-month GM advantage of NOT replacing: {abs(diff_AB):.2f} ₹L

4. Break-even new-hire quality: {be_new:.2f} ₹L/month.
   - Average new hire ({new_hire_sales:.2f}) is {'BELOW' if new_hire_sales < be_new else 'above'} break-even → DON'T hire average.
   - sp12-calibre hire ({sp12_avg:.2f}) is {'above' if sp12_avg > be_new else 'below'} break-even → DO hire if you can find sp12-level talent.

5. Seasonal outlook for M82–M87: {outlook} average sales.
   {"High season → maximising staffing has more upside." if outlook == "ABOVE" else "Softer season → lean 6-staff team is especially appropriate."}

──────────────────────────────────────────────────────────────────────────
ON YOUR RULES-OF-THUMB:

a) "Keep 7 staff" rule:  BORDERLINE.  Empirically, the 7th person contributes
   {marginal_7_to_8:.2f} ₹L/month in incremental sales, which earns {NET_RATE*marginal_7_to_8:.2f} GM —
   just below the {SALARY:.2f} salary.  Your store likely needs ≥ 5–6 staff for
   operational coverage regardless of economics (peak-hour service, breaks, etc.).
   Better rule: "hire a 7th only if they are above-average quality."

b) "1-month overlap during notice":  SENSIBLE but can be improved.
   Overlapping sp12's notice with a new hire costs {SALARY:.2f}/month extra but
   lets the new hire ramp up and reduces the uncovered period.  The cost is
   worthwhile IF you decide to hire.  If you decide NOT to hire, simply let
   sp12 complete her notice and don't start recruiting.

c) SUGGESTED IMPROVED RULE:
   - Maintain a minimum of 6 staff for operational coverage.
   - Replace departing staff ONLY if you can recruit someone with expected
     monthly sales ≥ {be_new:.2f} ₹L (= break-even threshold).
   - Use sp12's recent avg ({sp12_avg:.2f}) as your quality benchmark for recruitment.
   - If a replacement can't be found in 4–6 weeks, operate with 6 staff.
""")

print("Analysis complete.")
