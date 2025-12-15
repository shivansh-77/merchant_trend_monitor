
import pandas as pd
from dateutil import parser as date_parser
from pathlib import Path


def load_daily_transactions(path: str | Path) -> pd.DataFrame:
    """Load raw daily merchant transactions from CSV.

    Expected columns: date, merchant, amount
    """
    df = pd.read_csv(path)
    if "date" not in df.columns or "merchant" not in df.columns or "amount" not in df.columns:
        raise ValueError("Input CSV must contain 'date', 'merchant', and 'amount' columns.")

    # Parse dates
    df["date"] = df["date"].apply(lambda x: date_parser.parse(str(x)).date())

    # Coerce amount to float
    df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
    df = df.dropna(subset=["amount"])

    return df
