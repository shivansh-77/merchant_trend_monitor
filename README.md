
# 📊 Merchant Trend & Anomaly Monitoring System

A Python-based project that simulates a **real-world data QA and trend monitoring pipeline**.

This system ingests daily merchant transaction data, computes key trend metrics, and detects anomalies such as spikes, drops, and missing activity. It is designed to showcase skills relevant for **Data QA / Data Analyst roles**, including time-series analysis, anomaly detection, and reporting.

## 🚀 Features

- Loads daily merchant transactions from CSV.
- Aggregates data to daily totals per merchant.
- Computes:
  - Daily total amount
  - 7-day rolling mean and standard deviation
  - Day-over-day percentage change
  - Z-score for anomaly detection
- Detects anomalies:
  - Spikes (sudden increases)
  - Drops (sudden decreases)
  - Periods of missing activity
- Assigns severity levels:
  - LOW / MEDIUM / HIGH / CRITICAL
- Generates 3 main output reports:
  - `merchant_daily.csv` – daily metrics
  - `trend_summary.csv` – per-merchant trend and stability
  - `anomalies.csv` – detailed anomaly log with severity and human-readable messages

## 🏗 Project Structure

```text
merchant_trend_monitor/
├─ README.md
├─ requirements.txt
├─ .gitignore
├─ src/
│  ├─ __init__.py
│  ├─ config.py
│  ├─ loader.py
│  ├─ metrics.py
│  ├─ anomalies.py
│  ├─ reporter.py
│  └─ main.py
└─ data/
   ├─ raw/
   │  └─ daily_transactions_sample.csv
   ├─ processed/
   └─ reports/
```

## ⚙️ Setup Instructions

1. **Clone the repository / download the folder**

   ```bash
   git clone https://github.com/<your-username>/merchant_trend_monitor.git
   cd merchant_trend_monitor
   ```

2. **Create and activate a virtual environment**

   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS / Linux
   # source venv/bin/activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Inspect sample data**

   Open `data/raw/daily_transactions_sample.csv` to see the structure:

   - `date`
   - `merchant`
   - `amount`

5. **Run the trend monitoring pipeline**

   ```bash
   python -m src.main
   ```

   This will generate:

   - `data/processed/merchant_daily.csv`
   - `data/reports/trend_summary.csv`
   - `data/reports/anomalies.csv`

## 📁 Output Reports

### 1️⃣ merchant_daily.csv

Contains per-merchant per-day metrics, including:

- date
- merchant
- total_amount
- rolling_7d_mean
- rolling_7d_std
- pct_change_prev_day
- z_score

### 2️⃣ trend_summary.csv

Summarizes trend and stability for each merchant:

- merchant
- total_days
- total_amount
- avg_daily_amount
- std_daily_amount
- anomaly_count (can be derived by joining with anomalies)
- last_activity_date
- stability_score (higher = more stable)

### 3️⃣ anomalies.csv

Detailed anomaly log with:

- date
- merchant
- total_amount
- rolling_7d_mean
- pct_change_vs_mean
- z_score
- anomaly_type (Spike / Drop / Missing)
- severity (LOW / MEDIUM / HIGH / CRITICAL)
- description (human-readable message)

## 🔍 Anomaly Detection Logic (High-Level)

- Compute a 7-day rolling mean and standard deviation for each merchant.
- Compute percentage deviation from the rolling mean and z-score.
- Classify anomalies using thresholds defined in `src/config.py`, e.g.:
  - Spike: amount >> rolling mean
  - Drop: amount << rolling mean
  - Missing: no activity for N+ consecutive days

Severity is assigned based on how extreme the deviation is.

## 🧠 Skills Demonstrated

- Time-series data analysis
- Rolling window metrics
- Anomaly detection (z-score and rule-based)
- Data QA and consistency checking
- Python + pandas for data processing
- Modular, production-style code structure
- Generating structured reports for downstream analysis

## 📌 Future Enhancements

- Add configurable rolling window sizes (e.g. 7/14/30 days).
- Add merchant segmentation (e.g. by category / size).
- Integrate visualizations (matplotlib / plotly).
- Add a basic Streamlit dashboard for interactive anomaly review.
