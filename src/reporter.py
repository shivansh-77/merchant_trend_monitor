
import os
import pandas as pd


def save_daily_metrics(df_daily: pd.DataFrame, output_dir: str) -> str:
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "merchant_daily.csv")
    df_daily.to_csv(path, index=False)
    return path


def build_trend_summary(df_daily: pd.DataFrame) -> pd.DataFrame:
    if df_daily.empty:
        return pd.DataFrame()

    summary = (
        df_daily.groupby("merchant", as_index=False)
                .agg(
                    total_days=("date", "nunique"),
                    total_amount=("total_amount", "sum"),
                    avg_daily_amount=("total_amount", "mean"),
                    std_daily_amount=("total_amount", "std"),
                    last_activity_date=("date", "max"),
                )
    )

    # Stability score: higher is better (inverse of std/mean)
    summary["stability_score"] = 0.0
    mask = summary["avg_daily_amount"] > 0
    summary.loc[mask, "stability_score"] = (
        summary.loc[mask, "avg_daily_amount"] / (1.0 + summary.loc[mask, "std_daily_amount"].fillna(0))
    )

    return summary


def save_trend_summary(df_summary: pd.DataFrame, output_dir: str) -> str:
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "trend_summary.csv")
    df_summary.to_csv(path, index=False)
    return path


def save_anomalies(df_anomalies: pd.DataFrame, df_missing: pd.DataFrame, output_dir: str) -> str:
    os.makedirs(output_dir, exist_ok=True)
    combined = pd.concat([df_anomalies, df_missing], ignore_index=True, sort=False)
    if "date" in combined.columns:
        combined = combined.sort_values(["merchant", "date"], na_position="last")
    path = os.path.join(output_dir, "anomalies.csv")
    combined.to_csv(path, index=False)
    return path
