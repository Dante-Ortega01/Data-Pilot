"""Analyze and clean a CSV file locally with pandas.

Usage: python datapilot.py input.csv [--output cleaned.csv]
"""
from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd


def analyze(input_path: Path, output_path: Path | None = None) -> pd.DataFrame:
    """Print a compact profile, fill missing values and optionally export CSV."""
    frame = pd.read_csv(input_path)
    print(f"Rows: {len(frame)} | Columns: {len(frame.columns)}")
    print("\nMissing values by column:")
    print(frame.isna().sum().to_string())
    numeric = frame.select_dtypes(include="number")
    if not numeric.empty:
        print("\nNumeric summary:")
        print(numeric.describe().to_string())

    cleaned = frame.copy()
    for column in cleaned.columns:
        if pd.api.types.is_numeric_dtype(cleaned[column]):
            median = cleaned[column].median()
            cleaned[column] = cleaned[column].fillna(median if pd.notna(median) else 0)
        else:
            cleaned[column] = cleaned[column].fillna("")

    if output_path:
        cleaned.to_csv(output_path, index=False)
        print(f"\nCleaned file written to: {output_path}")
    return cleaned


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Path to a CSV file")
    parser.add_argument("--output", type=Path, help="Optional cleaned CSV destination")
    args = parser.parse_args()
    if not args.input.is_file():
        parser.error(f"Input file does not exist: {args.input}")
    analyze(args.input, args.output)


if __name__ == "__main__":
    main()
