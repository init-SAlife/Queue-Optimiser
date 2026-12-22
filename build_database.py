"""Builds bank.db from the 12 monthly files.

1. Download the 12 files (the link is in the README) and put them in a folder called raw.
2. Run: python build_database.py
"""
import sqlite3
from pathlib import Path

import pandas as pd

MONTHS = ["January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December"]
EXPECTED_CALLS = 444448


def read_month(month):
    """Read one monthly file (zip, txt or csv) into a table."""
    files = sorted(f for f in Path("raw").glob("*") if f.name.lower().startswith(month.lower()))
    if not files:
        raise SystemExit(f"No file for {month} in the raw folder.")
    # columns are split by tabs, or by commas if that gives only one column
    calls = pd.read_csv(files[0], sep="\t", low_memory=False)
    if len(calls.columns) == 1:
        calls = pd.read_csv(files[0], low_memory=False)
    calls.insert(0, "month", month)
    return calls


if __name__ == "__main__":
    calls = pd.concat([read_month(month) for month in MONTHS], ignore_index=True)

    conn = sqlite3.connect("bank.db")
    calls.to_sql("calls", conn, if_exists="replace", index=False)
    conn.close()

    print("calls saved:", len(calls), "| expected:", EXPECTED_CALLS)
