"""
Reusable staffing recommendation script for branded retail stores.

Input format (CSV):
- First column: Month
- Second column: Sales (store total)
- Remaining columns: sale sp1, sale sp2, ... sale spN

Example:
    python recommend_staffing.py --input shop_data.csv --resigned-sp sp12
"""

from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from typing import Dict, List

import numpy as np
import pandas as pd


@dataclass
class Config:
    salary_per_person: float = 3.0
    gross_margin_rate: float = 0.50
    commission_rate: float = 0.05
    horizon_months: int = 6
    look_back_months: int = 12
    ramp_months: int = 2
    ramp_fraction: float = 0.50

    @property
    def net_rate(self) -> float:
        return self.gross_margin_rate - self.commission_rate


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Analyze salesperson-level monthly CSV and recommend staffing decision."
    )
    parser.add_argument("--input", required=True, help="Path to input CSV file")
    parser.add_argument(
        "--resigned-sp",
        required=True,
        help="Resigned salesperson id (e.g., sp12). Must match CSV salesperson columns.",
    )
    parser.add_argument("--salary", type=float, default=3.0, help="Salary per person per month")
    parser.add_argument("--gross-margin", type=float, default=0.50, help="Gross margin rate")
    parser.add_argument("--commission", type=float, default=0.05, help="Commission rate")
    parser.add_argument("--horizon", type=int, default=6, help="Forward projection months")
    parser.add_argument("--look-back", type=int, default=12, help="Recent look-back months")
    parser.add_argument("--ramp-months", type=int, default=2, help="New-hire ramp-up months")
    parser.add_argument(
        "--ramp-fraction",
        type=float,
        default=0.50,
        help="New-hire productivity fraction during ramp-up",
    )
    parser.add_argument(
        "--json-out",
        default="",
        help="Optional path to write machine-readable JSON result",
    )
    return parser.parse_args()


def normalize_sp_col(col: str) -> str:
    name = col.strip()
    if name.lower().startswith("sale "):
        return name[5:].strip().lower()
    return name.lower()


def validate_and_load(csv_path: str) -> tuple[pd.DataFrame, pd.Series, pd.DataFrame, List[str]]:
    raw = pd.read_csv(csv_path)
    raw.columns = [c.strip() for c in raw.columns]

    if len(raw.columns) < 3:
        raise ValueError("CSV must have at least Month, Sales and one salesperson column")

    required = {"Month", "Sales"}
    if not required.issubset(set(raw.columns)):
        raise ValueError("CSV must include 'Month' and 'Sales' columns")

    # Keep chronological order by Month
    raw = raw.sort_values("Month").reset_index(drop=True)
    raw["Month"] = raw["Month"].astype(int)

    sp_cols = [c for c in raw.columns if c.lower().startswith("sale sp")]
    if not sp_cols:
        raise ValueError("No salesperson columns found. Expected columns like 'sale sp12'.")

    sp_df = raw[sp_cols].copy()
    sp_df.columns = [normalize_sp_col(c) for c in sp_df.columns]

    # Coerce numeric, fill nulls with zero
    total_sales = pd.to_numeric(raw["Sales"], errors="coerce").fillna(0.0)
    sp_df = sp_df.apply(pd.to_numeric, errors="coerce").fillna(0.0)

    # Set month as index
    month_idx = raw["Month"].astype(int)
    total_sales.index = month_idx
    sp_df.index = month_idx

    # If per-SP totals and total Sales differ due to rounding/noise, trust provided total Sales
    return raw, total_sales, sp_df, list(sp_df.columns)


def gm(net_rate: float, monthly_sales: float, headcount: int, salary: float) -> float:
    return net_rate * monthly_sales - salary * headcount


def scenario_projection(
    net_rate: float,
    salary: float,
    horizon: int,
    ramp_months: int,
    ramp_fraction: float,
    resigned_avg: float,
    remaining_sum: float,
    replacement_full_sales: float,
    est_sales_6: float,
    remaining_count: int,
) -> Dict[str, Dict[str, List[float] | float]]:
    # A: replace with average new hire
    sales_a: List[float] = []
    gm_a: List[float] = []
    n_a: List[int] = []

    for m in range(1, horizon + 1):
        if m == 1:
            n = remaining_count + 2
            s = remaining_sum + resigned_avg + ramp_fraction * replacement_full_sales
        elif m <= ramp_months:
            n = remaining_count + 1
            s = remaining_sum + ramp_fraction * replacement_full_sales
        else:
            n = remaining_count + 1
            s = remaining_sum + replacement_full_sales
        sales_a.append(float(s))
        gm_a.append(float(gm(net_rate, s, n, salary)))
        n_a.append(n)

    # B: do not replace
    sales_b: List[float] = []
    gm_b: List[float] = []
    n_b: List[int] = []

    for m in range(1, horizon + 1):
        if m == 1:
            n = remaining_count + 1
            s = remaining_sum + resigned_avg
        else:
            n = remaining_count
            s = est_sales_6
        sales_b.append(float(s))
        gm_b.append(float(gm(net_rate, s, n, salary)))
        n_b.append(n)

    # C: replace with top-quality hire equal to resigned seller
    sales_c: List[float] = []
    gm_c: List[float] = []
    n_c: List[int] = []

    for m in range(1, horizon + 1):
        if m == 1:
            n = remaining_count + 2
            s = remaining_sum + resigned_avg + ramp_fraction * resigned_avg
        elif m <= ramp_months:
            n = remaining_count + 1
            s = remaining_sum + ramp_fraction * resigned_avg
        else:
            n = remaining_count + 1
            s = remaining_sum + resigned_avg
        sales_c.append(float(s))
        gm_c.append(float(gm(net_rate, s, n, salary)))
        n_c.append(n)

    return {
        "A_replace_avg_hire": {
            "sales": sales_a,
            "gm": gm_a,
            "headcount": n_a,
            "gm_total": float(sum(gm_a)),
        },
        "B_no_replace": {
            "sales": sales_b,
            "gm": gm_b,
            "headcount": n_b,
            "gm_total": float(sum(gm_b)),
        },
        "C_replace_top_hire": {
            "sales": sales_c,
            "gm": gm_c,
            "headcount": n_c,
            "gm_total": float(sum(gm_c)),
        },
    }


def run_analysis(csv_path: str, resigned_sp: str, cfg: Config) -> Dict[str, object]:
    _, total_sales, sp_df, sp_names = validate_and_load(csv_path)

    resigned_sp = resigned_sp.strip().lower()
    if resigned_sp not in sp_names:
        raise ValueError(
            f"Resigned salesperson '{resigned_sp}' not found. Available: {', '.join(sp_names)}"
        )

    months = list(total_sales.index)
    latest_month = int(max(months))

    active = sp_df > 0
    if latest_month not in active.index:
        raise ValueError("Latest month not found after parsing data")

    current_active_mask = active.loc[latest_month]
    current_staff = current_active_mask[current_active_mask].index.tolist()

    if resigned_sp not in current_staff:
        raise ValueError(
            f"{resigned_sp} is not active in latest month {latest_month}; "
            "please pass the salesperson who is resigning now."
        )

    remaining = [s for s in current_staff if s != resigned_sp]
    if not remaining:
        raise ValueError("No remaining staff after removing resigned person")

    look_back = min(cfg.look_back_months, len(months))
    recent_months = months[-look_back:]

    rec_sp = sp_df.loc[recent_months]
    rec_total = total_sales.loc[recent_months]

    rec_active = rec_sp > 0
    rec_stats = pd.DataFrame(
        {
            "months_active": rec_active.sum(),
            "avg_sales": rec_sp.where(rec_sp > 0).mean(),
            "total_sales": rec_sp.sum(),
        }
    )
    rec_stats = rec_stats[rec_stats["months_active"] > 0]

    resigned_series = rec_sp[resigned_sp]
    resigned_avg = float(resigned_series[resigned_series > 0].mean())
    resigned_share = float(resigned_series.sum() / rec_total.sum() * 100.0)

    resigned_net_monthly = float(cfg.net_rate * resigned_avg - cfg.salary_per_person)

    remaining_avg_series = rec_stats.loc[rec_stats.index.isin(remaining), "avg_sales"]
    remaining_sum = float(remaining_avg_series.sum())
    replacement_full_sales = float(remaining_avg_series.mean())

    # Empirical headcount to sales mapping
    headcount_all = active.sum(axis=1)
    emp = pd.DataFrame({"headcount": headcount_all, "sales": total_sales})
    emp_stats = emp.groupby("headcount")["sales"].agg(["mean", "count", "std"]).sort_index()

    if 7 in emp_stats.index and 8 in emp_stats.index:
        avg_7 = float(emp_stats.loc[7, "mean"])
        avg_8 = float(emp_stats.loc[8, "mean"])
        marginal_7_to_8 = avg_8 - avg_7
    else:
        # Fallback for other shops: slope from simple regression Sales ~ headcount
        x = emp["headcount"].astype(float).values
        y = emp["sales"].astype(float).values
        if len(np.unique(x)) < 2:
            marginal_7_to_8 = 0.0
        else:
            slope = np.polyfit(x, y, 1)[0]
            marginal_7_to_8 = float(slope)

    # 6-staff estimate from 7-staff minus marginal, adjusted to recent level
    if 7 in emp_stats.index:
        avg_7 = float(emp_stats.loc[7, "mean"])
    else:
        avg_7 = float(total_sales.mean())

    avg_store_recent = float(rec_total.mean())
    est_sales_6 = avg_7 - marginal_7_to_8
    est_sales_6_adj = est_sales_6 + (avg_store_recent - avg_7)

    scenarios = scenario_projection(
        net_rate=cfg.net_rate,
        salary=cfg.salary_per_person,
        horizon=cfg.horizon_months,
        ramp_months=cfg.ramp_months,
        ramp_fraction=cfg.ramp_fraction,
        resigned_avg=resigned_avg,
        remaining_sum=remaining_sum,
        replacement_full_sales=replacement_full_sales,
        est_sales_6=est_sales_6_adj,
        remaining_count=len(remaining),
    )

    gm_a = scenarios["A_replace_avg_hire"]["gm_total"]
    gm_b = scenarios["B_no_replace"]["gm_total"]
    gm_c = scenarios["C_replace_top_hire"]["gm_total"]

    # Break-even hire quality vs no-replace steady state
    # net_rate * (remaining_sum + s_new) - 7*salary = net_rate * est_sales_6_adj - 6*salary
    break_even_new_hire_sales = float(
        (cfg.net_rate * (est_sales_6_adj - remaining_sum) + cfg.salary_per_person) / cfg.net_rate
    )

    recommendation = (
        f"Do NOT replace {resigned_sp} with an average new hire."
        if gm_b >= gm_a
        else f"Replace {resigned_sp}; average-hire scenario is financially better."
    )

    recommendation_secondary = (
        f"Even a top-hire scenario is weaker than no-replace in this model."
        if gm_b >= gm_c
        else f"Top-hire replacement is viable if you can recruit close to {resigned_sp}'s level."
    )

    result: Dict[str, object] = {
        "inputs": {
            "csv": csv_path,
            "resigned_sp": resigned_sp,
            "salary": cfg.salary_per_person,
            "gross_margin_rate": cfg.gross_margin_rate,
            "commission_rate": cfg.commission_rate,
            "net_rate": cfg.net_rate,
            "horizon_months": cfg.horizon_months,
            "look_back_months": look_back,
            "ramp_months": cfg.ramp_months,
            "ramp_fraction": cfg.ramp_fraction,
        },
        "data_summary": {
            "months": len(months),
            "latest_month": latest_month,
            "salespeople_tracked": len(sp_names),
            "current_staff_count": len(current_staff),
            "current_staff": current_staff,
            "avg_store_sales_recent": avg_store_recent,
        },
        "resigned_person": {
            "name": resigned_sp,
            "recent_avg_sales": resigned_avg,
            "recent_share_pct": resigned_share,
            "net_monthly_contribution": resigned_net_monthly,
        },
        "empirical": {
            "headcount_sales_table": emp_stats.round(4).to_dict(orient="index"),
            "marginal_sales_near_current": marginal_7_to_8,
            "breakeven_incremental_sales": cfg.salary_per_person / cfg.net_rate,
            "estimated_sales_with_one_less_staff": est_sales_6_adj,
        },
        "scenarios": scenarios,
        "comparison": {
            "replace_avg_minus_no_replace": gm_a - gm_b,
            "replace_top_minus_no_replace": gm_c - gm_b,
            "break_even_new_hire_sales": break_even_new_hire_sales,
        },
        "recommendation": {
            "primary": recommendation,
            "secondary": recommendation_secondary,
            "best_scenario": max(
                [
                    ("A_replace_avg_hire", gm_a),
                    ("B_no_replace", gm_b),
                    ("C_replace_top_hire", gm_c),
                ],
                key=lambda x: x[1],
            )[0],
        },
    }

    return result


def print_report(result: Dict[str, object]) -> None:
    sep = "=" * 78
    print(sep)
    print("STAFFING RECOMMENDATION REPORT")
    print(sep)

    data = result["data_summary"]
    resigned = result["resigned_person"]
    cmp_ = result["comparison"]
    rec = result["recommendation"]

    print(f"Months analyzed                  : {data['months']}")
    print(f"Latest month                     : {data['latest_month']}")
    print(f"Current active staff count       : {data['current_staff_count']}")
    print(f"Current active staff             : {', '.join(data['current_staff'])}")
    print(f"Avg store sales (recent)         : {data['avg_store_sales_recent']:.2f}")

    print("\nResigned salesperson")
    print(f"  Name                           : {resigned['name']}")
    print(f"  Recent avg monthly sales       : {resigned['recent_avg_sales']:.2f}")
    print(f"  Recent sales share             : {resigned['recent_share_pct']:.2f}%")
    print(f"  Net monthly contribution       : {resigned['net_monthly_contribution']:.2f}")

    scenarios = result["scenarios"]
    print("\n6-month scenario totals (gross margin)")
    print(f"  A_replace_avg_hire             : {scenarios['A_replace_avg_hire']['gm_total']:.2f}")
    print(f"  B_no_replace                   : {scenarios['B_no_replace']['gm_total']:.2f}")
    print(f"  C_replace_top_hire             : {scenarios['C_replace_top_hire']['gm_total']:.2f}")

    print("\nScenario deltas vs no-replace")
    print(f"  A - B                          : {cmp_['replace_avg_minus_no_replace']:+.2f}")
    print(f"  C - B                          : {cmp_['replace_top_minus_no_replace']:+.2f}")
    print(f"  Break-even new-hire sales      : {cmp_['break_even_new_hire_sales']:.2f}")

    print("\nRecommendation")
    print(f"  Primary                        : {rec['primary']}")
    print(f"  Secondary                      : {rec['secondary']}")
    print(f"  Best scenario                  : {rec['best_scenario']}")
    print(sep)


def main() -> None:
    args = parse_args()
    cfg = Config(
        salary_per_person=args.salary,
        gross_margin_rate=args.gross_margin,
        commission_rate=args.commission,
        horizon_months=args.horizon,
        look_back_months=args.look_back,
        ramp_months=args.ramp_months,
        ramp_fraction=args.ramp_fraction,
    )

    result = run_analysis(args.input, args.resigned_sp, cfg)
    print_report(result)

    if args.json_out:
        with open(args.json_out, "w", encoding="utf-8") as f:
            json.dump(result, f, indent=2)
        print(f"Wrote JSON output to: {args.json_out}")


if __name__ == "__main__":
    main()
