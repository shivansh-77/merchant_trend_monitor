
import pandas as pd
from .config import (
    ANOMALY_PCT_THRESHOLD,
    Z_SCORE_LOW,
    Z_SCORE_MEDIUM,
    Z_SCORE_HIGH,
    Z_SCORE_CRITICAL,
    MISSING_DAYS_THRESHOLD,
)


def _severity_from_z(z: float) -> str:
    """Map z-score to severity string."""
    z_abs = abs(z)
    if z_abs >= Z_SCORE_CRITICAL:
        return "CRITICAL"
    if z_abs >= Z_SCORE_HIGH:
        return "HIGH"
    if z_abs >= Z_SCORE_MEDIUM:
        return "MEDIUM"
    if z_abs >= Z_SCORE_LOW:
        return "LOW"
    return "INFO"


def detect_spike_drop_anomalies(daily: pd.DataFrame) -> pd.DataFrame:
    """Detect spike/drop anomalies based on deviation from rolling mean and z-score."""
    df = daily.copy()

    # Percentage deviation vs rolling mean
    df["pct_change_vs_mean"] = 0.0
    mask_mean = df["rolling_7d_mean"] > 0
    df.loc[mask_mean, "pct_change_vs_mean"] = (
        (df["total_amount"] - df["rolling_7d_mean"]) / df["rolling_7d_mean"]
    )

    # Base anomaly mask
    anomaly_mask = (
        df["rolling_7d_mean"].notna()
        & (df["pct_change_vs_mean"].abs() >= ANOMALY_PCT_THRESHOLD)
    )

    anomalies = df[anomaly_mask].copy()
    if anomalies.empty:
        return anomalies

    def classify_row(row):
        if row["pct_change_vs_mean"] > 0:
            return "Spike"
        else:
            return "Drop"

    anomalies["anomaly_type"] = anomalies.apply(classify_row, axis=1)
    anomalies["severity"] = anomalies["z_score"].apply(_severity_from_z)

    def build_description(row):
        pct = row["pct_change_vs_mean"] * 100
        return (
            f"{row['merchant']}: {row['anomaly_type'].upper()} — "
            f"amount {pct:+.1f}% vs 7d mean (z={row['z_score']:.2f})."
        )

    anomalies["description"] = anomalies.apply(build_description, axis=1)
    return anomalies[
        [
            "merchant",
            "date",
            "total_amount",
            "rolling_7d_mean",
            "pct_change_vs_mean",
            "z_score",
            "anomaly_type",
            "severity",
            "description",
        ]
    ]


def detect_missing_activity(daily: pd.DataFrame) -> pd.DataFrame:
    """Detect merchants with prolonged periods of missing activity."""
    if daily.empty:
        return pd.DataFrame()

    records = []
    for merchant, grp in daily.groupby("merchant"):
        grp = grp.sort_values("date")
        dates = grp["date"].tolist()
        for prev, curr in zip(dates, dates[1:]):
            gap = (curr - prev).days
            if gap > MISSING_DAYS_THRESHOLD:
                records.append(
                    {
                        "merchant": merchant,
                        "date": curr,
                        "gap_days": gap,
                        "anomaly_type": "Missing",
                        "severity": "HIGH" if gap <= MISSING_DAYS_THRESHOLD * 2 else "CRITICAL",
                        "description": (
                            f"{merchant}: MISSING — no activity for {gap} days "
                            f"between {prev} and {curr}."
                        ),
                    }
                )

    if not records:
        return pd.DataFrame()

    return pd.DataFrame(records)
