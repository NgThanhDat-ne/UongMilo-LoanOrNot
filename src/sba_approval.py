"""Shared definitions for the National SBA approval analyses (Q5 and Q6)."""

from pathlib import Path

import numpy as np
import pandas as pd

# It's used for reading columns which are requested from SBAnational.csv
def read_loans(columns):
    path = Path(__file__).resolve().parents[1] / "data" / "raw" / "SBAnational.csv"
    if not path.is_file():
        raise FileNotFoundError(f"Place SBAnational.csv at {path} (see README.md).")
    return pd.read_csv(path, usecols=columns, dtype="string")

# Remove '$' and ',', then turn from string to numeric variables.
def dollars(values):
    cleaned = values.str.strip().str.replace(r"[$,]", "", regex=True)
    return pd.to_numeric(cleaned, errors="coerce").astype(float)

    # The source codebook defines 1 = existing and 2 = new.
def business_type(values):
    return values.str.strip().map({"1": "Established", "2": "New"})

# Seperate money loan into ranges.
def loan_size(amount):
    return pd.cut(
        amount.where(amount.gt(0)),
        bins=[0, 50_000, 150_000, 350_000, 1_000_000, np.inf],
        labels=["≤50k", "50k–150k", "150k–350k", "350k–1m", ">1m"],
    )
