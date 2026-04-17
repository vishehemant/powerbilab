#!/usr/bin/env python3
"""
Compare MicroStrategy and Power BI report exports for data validation.

Usage:
    python compare_reports.py \
        --mstr-file exports/mstr_monthly_sales.xlsx \
        --pbi-file exports/pbi_monthly_sales.xlsx \
        --key-columns "Year,Month,Product Category" \
        --value-columns "Revenue,COGS,Gross Profit,Gross Margin %" \
        --tolerance 0.01

    python compare_reports.py \
        --mstr-file exports/mstr_data.csv \
        --pbi-file exports/pbi_data.csv \
        --key-columns "Region" \
        --value-columns "Total Revenue" \
        --tolerance 0.01 \
        --output comparison_result.xlsx
"""

import argparse
import sys
from pathlib import Path

import pandas as pd
from tabulate import tabulate


def load_file(filepath):
    """Load a CSV or Excel file into a DataFrame."""
    path = Path(filepath)
    if path.suffix.lower() in (".xlsx", ".xls"):
        return pd.read_excel(filepath)
    elif path.suffix.lower() == ".csv":
        return pd.read_csv(filepath)
    else:
        raise ValueError(f"Unsupported file format: {path.suffix}")


def normalize_column_names(df):
    """Normalize column names: strip whitespace, lowercase."""
    df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]
    return df


def compare_reports(mstr_df, pbi_df, key_columns, value_columns, tolerance):
    """Compare two DataFrames and return comparison results."""
    results = {
        "summary": {},
        "mismatches": [],
        "missing_in_pbi": [],
        "missing_in_mstr": [],
    }

    results["summary"]["mstr_rows"] = len(mstr_df)
    results["summary"]["pbi_rows"] = len(pbi_df)

    norm_keys = [k.strip().lower().replace(" ", "_") for k in key_columns]
    norm_values = [v.strip().lower().replace(" ", "_") for v in value_columns]

    mstr_df = normalize_column_names(mstr_df.copy())
    pbi_df = normalize_column_names(pbi_df.copy())

    for col in norm_keys + norm_values:
        if col not in mstr_df.columns:
            print(f"Warning: Column '{col}' not found in MSTR file. Available: {list(mstr_df.columns)}")
            return results
        if col not in pbi_df.columns:
            print(f"Warning: Column '{col}' not found in PBI file. Available: {list(pbi_df.columns)}")
            return results

    merged = pd.merge(
        mstr_df[norm_keys + norm_values],
        pbi_df[norm_keys + norm_values],
        on=norm_keys,
        how="outer",
        suffixes=("_mstr", "_pbi"),
        indicator=True,
    )

    missing_in_pbi = merged[merged["_merge"] == "left_only"]
    missing_in_mstr = merged[merged["_merge"] == "right_only"]
    matched = merged[merged["_merge"] == "both"]

    results["missing_in_pbi"] = missing_in_pbi[norm_keys].to_dict("records")
    results["missing_in_mstr"] = missing_in_mstr[norm_keys].to_dict("records")

    mismatch_count = 0
    for _, row in matched.iterrows():
        for val_col in norm_values:
            mstr_val = row[f"{val_col}_mstr"]
            pbi_val = row[f"{val_col}_pbi"]

            if pd.isna(mstr_val) and pd.isna(pbi_val):
                continue

            if pd.isna(mstr_val) or pd.isna(pbi_val):
                mismatch = {col: row.get(col, row.get(f"{col}_mstr", "")) for col in norm_keys}
                mismatch["column"] = val_col
                mismatch["mstr_value"] = mstr_val
                mismatch["pbi_value"] = pbi_val
                mismatch["difference"] = "NULL mismatch"
                results["mismatches"].append(mismatch)
                mismatch_count += 1
                continue

            diff = abs(float(mstr_val) - float(pbi_val))
            if diff > tolerance:
                mismatch = {col: row.get(col, row.get(f"{col}_mstr", "")) for col in norm_keys}
                mismatch["column"] = val_col
                mismatch["mstr_value"] = float(mstr_val)
                mismatch["pbi_value"] = float(pbi_val)
                mismatch["difference"] = round(diff, 6)
                mismatch["pct_difference"] = (
                    round(diff / abs(float(mstr_val)) * 100, 4) if float(mstr_val) != 0 else "INF"
                )
                results["mismatches"].append(mismatch)
                mismatch_count += 1

    results["summary"]["matched_rows"] = len(matched)
    results["summary"]["mismatched_values"] = mismatch_count
    results["summary"]["missing_in_pbi"] = len(missing_in_pbi)
    results["summary"]["missing_in_mstr"] = len(missing_in_mstr)
    results["summary"]["pass"] = mismatch_count == 0 and len(missing_in_pbi) == 0 and len(missing_in_mstr) == 0

    return results


def print_results(results):
    """Print comparison results in a readable format."""
    print("\n" + "=" * 60)
    print("REPORT COMPARISON RESULTS")
    print("=" * 60)

    summary = results["summary"]
    print(f"\nMSTR Rows:        {summary.get('mstr_rows', 'N/A')}")
    print(f"PBI Rows:         {summary.get('pbi_rows', 'N/A')}")
    print(f"Matched Rows:     {summary.get('matched_rows', 'N/A')}")
    print(f"Missing in PBI:   {summary.get('missing_in_pbi', 'N/A')}")
    print(f"Missing in MSTR:  {summary.get('missing_in_mstr', 'N/A')}")
    print(f"Value Mismatches: {summary.get('mismatched_values', 'N/A')}")

    status = "PASS" if summary.get("pass") else "FAIL"
    print(f"\nOverall Status:   {status}")

    if results["mismatches"]:
        print(f"\nMismatched Values (showing first 20):")
        print(tabulate(results["mismatches"][:20], headers="keys", tablefmt="grid"))

    if results["missing_in_pbi"]:
        print(f"\nRows in MSTR but NOT in PBI (showing first 10):")
        print(tabulate(results["missing_in_pbi"][:10], headers="keys", tablefmt="grid"))

    if results["missing_in_mstr"]:
        print(f"\nRows in PBI but NOT in MSTR (showing first 10):")
        print(tabulate(results["missing_in_mstr"][:10], headers="keys", tablefmt="grid"))


def save_results(results, output_path):
    """Save comparison results to an Excel file."""
    with pd.ExcelWriter(output_path, engine="xlsxwriter") as writer:
        summary_df = pd.DataFrame([results["summary"]])
        summary_df.to_excel(writer, sheet_name="Summary", index=False)

        if results["mismatches"]:
            pd.DataFrame(results["mismatches"]).to_excel(writer, sheet_name="Mismatches", index=False)

        if results["missing_in_pbi"]:
            pd.DataFrame(results["missing_in_pbi"]).to_excel(writer, sheet_name="Missing in PBI", index=False)

        if results["missing_in_mstr"]:
            pd.DataFrame(results["missing_in_mstr"]).to_excel(writer, sheet_name="Missing in MSTR", index=False)

    print(f"\nResults saved to: {output_path}")


def main():
    parser = argparse.ArgumentParser(description="Compare MSTR and PBI report exports")
    parser.add_argument("--mstr-file", required=True, help="Path to MicroStrategy export file")
    parser.add_argument("--pbi-file", required=True, help="Path to Power BI export file")
    parser.add_argument("--key-columns", required=True, help="Comma-separated list of key columns")
    parser.add_argument("--value-columns", required=True, help="Comma-separated list of value columns to compare")
    parser.add_argument("--tolerance", type=float, default=0.01, help="Numeric tolerance for comparison")
    parser.add_argument("--output", help="Output Excel file for results")

    args = parser.parse_args()

    print(f"Loading MSTR file: {args.mstr_file}")
    mstr_df = load_file(args.mstr_file)

    print(f"Loading PBI file: {args.pbi_file}")
    pbi_df = load_file(args.pbi_file)

    key_cols = [c.strip() for c in args.key_columns.split(",")]
    val_cols = [c.strip() for c in args.value_columns.split(",")]

    print(f"Key columns: {key_cols}")
    print(f"Value columns: {val_cols}")
    print(f"Tolerance: {args.tolerance}")

    results = compare_reports(mstr_df, pbi_df, key_cols, val_cols, args.tolerance)
    print_results(results)

    if args.output:
        save_results(results, args.output)

    sys.exit(0 if results["summary"].get("pass") else 1)


if __name__ == "__main__":
    main()
