
import pandas as pd
from .config import ROLLING_WINDOW_DAYS, MIN_ROLLING_DAYS


def compute_daily_metrics(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate to daily totals and compute rolling metrics per merchant."""
    # Aggregate to daily totals per merchant
    daily = (
        df.groupby(["merchant", "date"], as_index=False)
          .agg(total_amount=("amount", "sum"))
    )

    # Sort for rolling calculations
    daily = daily.sort_values(["merchant", "date"])

    # Rolling mean & std per merchant
    daily["rolling_7d_mean"] = (
        daily.groupby("merchant")["total_amount"]
             .transform(lambda s: s.rolling(window=ROLLING_WINDOW_DAYS,
                                            min_periods=MIN_ROLLING_DAYS).mean())
    )
    daily["rolling_7d_std"] = (
        daily.groupby("merchant")["total_amount"]
             .transform(lambda s: s.rolling(window=ROLLING_WINDOW_DAYS,
                                            min_periods=MIN_ROLLING_DAYS).std())
    )

    # Previous day's total per merchant
    daily["prev_day_amount"] = (
        daily.groupby("merchant")["total_amount"].shift(1)
    )

    # Percentage change vs previous day
    daily["pct_change_prev_day"] = (
        (daily["total_amount"] - daily["prev_day_amount"]) / daily["prev_day_amount"]
    )

    # Z-score (vs rolling mean)
    daily["z_score"] = 0.0
    mask = (daily["rolling_7d_std"] > 0) & daily["rolling_7d_mean"].notna()
    daily.loc[mask, "z_score"] = (
        (daily.loc[mask, "total_amount"] - daily.loc[mask, "rolling_7d_mean"])
        / daily.loc[mask, "rolling_7d_std"]
    )

    return daily
