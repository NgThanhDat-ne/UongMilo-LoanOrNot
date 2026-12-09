"""Shared loading and grouping helpers for the Q5 and Q6 notebooks.

Both notebooks read ``data/processed/eda.parquet``, which notebook 01 writes
after parsing the dates, converting the dollar amounts to numbers and turning
``ApprovalFY`` into a four-digit integer (``1976A`` becomes 1976). Reading the
same prepared file keeps the two analyses on identical loan records.
"""

from pathlib import Path

import numpy as np
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
EDA_PATH = PROJECT_ROOT / "data" / "processed" / "eda.parquet"

# Gross approved amount bands (USD). An amount equal to a cutoff belongs to
# the band that ends at that cutoff, e.g. exactly 50,000 falls in "≤50k".
LOAN_SIZE_BINS = [0, 50_000, 150_000, 350_000, 1_000_000, np.inf]
LOAN_SIZE_LABELS = ["≤50k", "50k–150k", "150k–350k", "350k–1m", ">1m"]

# The source codebook defines NewExist 1 = existing and 2 = new business.
BUSINESS_LABELS = {"1": "Established", "2": "New"}


def read_loans(columns: list[str]) -> pd.DataFrame:
    """Read the requested columns from the prepared loan file.

    Raises FileNotFoundError when notebook 01 has not been run yet.
    """
    if not EDA_PATH.is_file():
        raise FileNotFoundError(
            f"{EDA_PATH} not found. Run notebooks/01_collection_exploration.ipynb "
            "first to create it (see README.md)."
        )
    return pd.read_parquet(EDA_PATH, columns=columns)


def business_type(codes: pd.Series) -> pd.Series:
    """Map ``NewExist`` codes to "Established" or "New".

    Any other code, such as ``0`` or a missing value, becomes missing.
    """
    return codes.astype("string").str.strip().map(BUSINESS_LABELS)


def loan_size(amount: pd.Series) -> pd.Series:
    """Assign each gross approved amount to a loan-size band.

    Missing or non-positive amounts get a missing band.
    """
    return pd.cut(
        amount.where(amount.gt(0)),
        bins=LOAN_SIZE_BINS,
        labels=LOAN_SIZE_LABELS,
    )
