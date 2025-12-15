
from pathlib import Path
from . import loader, metrics, anomalies, reporter

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_PATH = BASE_DIR / "data" / "raw" / "daily_transactions_sample.csv"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
REPORTS_DIR = BASE_DIR / "data" / "reports"


def main():
    print("Loading raw daily transactions from:", RAW_PATH)
    df_raw = loader.load_daily_transactions(RAW_PATH)
    print(f"Loaded {len(df_raw)} raw rows.")

    print("Computing daily metrics...")
    df_daily = metrics.compute_daily_metrics(df_raw)
    print(f"Computed daily metrics for {df_daily['merchant'].nunique()} merchants "
          f"over {df_daily['date'].nunique()} days.")

    print("Saving daily metrics...")
    daily_path = reporter.save_daily_metrics(df_daily, str(PROCESSED_DIR))
    print("Saved daily metrics to:", daily_path)

    print("Building trend summary...")
    df_summary = reporter.build_trend_summary(df_daily)
    summary_path = reporter.save_trend_summary(df_summary, str(REPORTS_DIR))
    print("Saved trend summary to:", summary_path)

    print("Detecting spike/drop anomalies...")
    df_anoms = anomalies.detect_spike_drop_anomalies(df_daily)
    print(f"Detected {len(df_anoms)} spike/drop anomalies.")

    print("Detecting missing-activity anomalies...")
    df_missing = anomalies.detect_missing_activity(df_daily)
    print(f"Detected {len(df_missing)} missing-activity anomalies.")

    anomalies_path = reporter.save_anomalies(df_anoms, df_missing, str(REPORTS_DIR))
    print("Saved anomalies report to:", anomalies_path)

    print("Done.")


if __name__ == "__main__":
    main()
