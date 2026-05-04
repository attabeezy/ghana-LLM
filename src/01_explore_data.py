"""
TEN Field Data Explorer
Reads all 5 source files and prints structure + basic stats.
Run: python src/01_explore_data.py
"""

import pandas as pd
import numpy as np
from pathlib import Path

DATA_DIR = Path(__file__).parent.parent / "data"

FILES = {
    "piac_monthly":    ("Copy_of_piac_monthly1.csv",              "csv"),
    "water_prod":      ("Monthly_Water_Production_1.xlsx",         "xlsx"),
    "ten_gas":         ("TEN_G_FINALL.xlsx",                       "xlsx"),
    "economics":       ("Money_talks.xlsx",                        "xlsx"),
    "daily_prod":      ("TEN_Daily_Production_OFM_Sheet.xlsx",     "xlsx"),
}


def load_file(name, filename, ftype):
    path = DATA_DIR / filename
    if not path.exists():
        print(f"  !! FILE NOT FOUND: {path}")
        return None
    try:
        if ftype == "csv":
            df = pd.read_csv(path, low_memory=False)
            return {"_default": df}
        else:
            xl = pd.ExcelFile(path)
            sheets = {}
            for sheet in xl.sheet_names:
                sheets[sheet] = xl.parse(sheet)
            return sheets
    except Exception as e:
        print(f"  !! Error loading {filename}: {e}")
        return None


def summarize(label, df):
    print(f"\n  --- Sheet/Table: {label} ---")
    print(f"  Shape: {df.shape[0]} rows × {df.shape[1]} cols")
    print(f"  Columns: {list(df.columns)}")
    # Detect date-like columns
    for col in df.columns:
        sample = df[col].dropna().head(5).tolist()
        dtype = str(df[col].dtype)
        print(f"    [{dtype}] {col}: {sample}")
    numeric = df.select_dtypes(include="number")
    if not numeric.empty:
        print(f"\n  Numeric summary:")
        print(numeric.describe().round(2).to_string())


def main():
    print("=" * 70)
    print("TEN FIELD — DATA INVENTORY")
    print("=" * 70)

    for key, (filename, ftype) in FILES.items():
        print(f"\n{'='*70}")
        print(f"FILE: {filename}  [{key}]")
        print("=" * 70)
        sheets = load_file(key, filename, ftype)
        if sheets is None:
            continue
        for sheet_name, df in sheets.items():
            summarize(sheet_name, df)

    print("\n" + "=" * 70)
    print("DONE — review above for column names before computing GTRI metrics")
    print("=" * 70)


if __name__ == "__main__":
    main()
