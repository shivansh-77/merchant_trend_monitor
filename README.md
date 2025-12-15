# 📊 Merchant Trend & Anomaly Monitoring System

> A Python-based project that simulates a real-world data QA and trend monitoring pipeline.

---

## 🎯 Overview

This system ingests daily merchant transaction data, computes key trend metrics, and detects anomalies such as spikes, drops, and missing activity.

Designed to showcase skills relevant for **Data QA / Data Analyst** roles, including time-series analysis, anomaly detection, and reporting.

---

## 🚀 Features

| Feature | Description |
|---------|-------------|
| 📥 Data Loading | Loads daily merchant transactions from CSV |
| 📊 Aggregation | Aggregates data to daily totals per merchant |
| 📈 Trend Metrics | 7-day rolling mean, std deviation, z-score |
| 🚨 Anomaly Detection | Detects spikes, drops, and missing activity |
| ⚠️ Severity Levels | LOW / MEDIUM / HIGH / CRITICAL |
| 📋 Reports | Generates 3 structured CSV reports |

---

## ⚡ What This Project Does

### 1️⃣ Computes Daily Metrics
- Daily total amount per merchant
- 7-day rolling mean and standard deviation
- Day-over-day percentage change
- Z-score for anomaly detection

### 2️⃣ Detects Anomalies

| Anomaly Type | Description |
|--------------|-------------|
| 🔺 Spike | Sudden increase in transaction amount |
| 🔻 Drop | Sudden decrease in transaction amount |
| ❌ Missing | No activity for N+ consecutive days |

### 3️⃣ Assigns Severity Levels

| Severity | Meaning |
|----------|---------|
| LOW | Minor deviation |
| MEDIUM | Notable deviation |
| HIGH | Significant deviation |
| CRITICAL | Extreme deviation requiring attention |

### 4️⃣ Generates Reports
- `merchant_daily.csv` – Daily metrics per merchant
- `trend_summary.csv` – Per-merchant trend and stability
- `anomalies.csv` – Detailed anomaly log with severity

---

## 📁 Project Structure

```
merchant_trend_monitor/
│
├── README.md
├── requirements.txt
├── .gitignore
│
├── src/
│   ├── __init__.py
│   ├── config.py          # Configuration & thresholds
│   ├── loader.py          # Data loading functions
│   ├── metrics.py         # Trend metric calculations
│   ├── anomalies.py       # Anomaly detection logic
│   ├── reporter.py        # Report generation
│   └── main.py            # Pipeline entry point
│
└── data/
    ├── raw/               # Input data
    │   └── daily_transactions_sample.csv
    ├── processed/         # Processed output
    └── reports/           # Generated reports
```

---

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Clone the Repository
```bash
git clone https://github.com/shivansh-77/merchant_trend_monitor.git
cd merchant_trend_monitor
```

### Step 2: Create Virtual Environment
```bash
python -m venv venv
```

### Step 3: Activate Environment

**Windows:**
```bash
venv\Scripts\activate
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

### Step 4: Install Dependencies
```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Pipeline

```bash
python -m src.main
```

This will generate:
1. `data/processed/merchant_daily.csv`
2. `data/reports/trend_summary.csv`
3. `data/reports/anomalies.csv`

---

## 📊 Output Reports

### 1️⃣ merchant_daily.csv

Daily metrics per merchant:

| Column | Description |
|--------|-------------|
| date | Transaction date |
| merchant | Merchant name |
| total_amount | Daily total |
| rolling_7d_mean | 7-day rolling average |
| rolling_7d_std | 7-day rolling std deviation |
| pct_change_prev_day | Day-over-day % change |
| z_score | Statistical z-score |

---

### 2️⃣ trend_summary.csv

Per-merchant trend summary:

| Column | Description |
|--------|-------------|
| merchant | Merchant name |
| total_days | Days with activity |
| total_amount | Sum of all transactions |
| avg_daily_amount | Average daily amount |
| std_daily_amount | Standard deviation |
| last_activity_date | Most recent transaction |
| stability_score | Higher = more stable |

---

### 3️⃣ anomalies.csv

Detailed anomaly log:

| Column | Description |
|--------|-------------|
| date | Anomaly date |
| merchant | Merchant name |
| total_amount | Transaction amount |
| rolling_7d_mean | Expected amount |
| pct_change_vs_mean | % deviation from mean |
| z_score | Statistical z-score |
| anomaly_type | Spike / Drop / Missing |
| severity | LOW / MEDIUM / HIGH / CRITICAL |
| description | Human-readable message |

---

## 🔍 Anomaly Detection Logic

```
1. Compute 7-day rolling mean and std for each merchant
2. Calculate % deviation from rolling mean
3. Compute z-score for statistical significance
4. Classify anomalies using thresholds (defined in config.py):
   - Spike: amount >> rolling mean
   - Drop: amount << rolling mean
   - Missing: no activity for N+ consecutive days
5. Assign severity based on deviation magnitude
```

---

## 🧠 Skills Demonstrated

| Skill | Description |
|-------|-------------|
| 📈 Time-Series Analysis | Rolling windows, trend detection |
| 🚨 Anomaly Detection | Z-score and rule-based classification |
| 🧹 Data QA | Consistency checking, validation |
| 🐍 Python + Pandas | Data processing & transformation |
| 🏗️ Modular Code | Production-style project structure |
| 📋 Reporting | Structured CSV outputs for analysis |

---

## 🛠️ Tech Stack

- **Python 3.8+** - Core programming language
- **Pandas** - Data manipulation & analysis
- **NumPy** - Numerical computations
- **CSV** - Data input/output format

---

## 🔮 Future Enhancements

- Add configurable rolling window sizes (7/14/30 days)
- Add merchant segmentation (by category/size)
- Integrate visualizations (Matplotlib/Plotly)
- Build a Streamlit dashboard for interactive anomaly review

---

## 👨‍💻 Author

**Shivansh Bajpai**

Data QA Engineer • Python Developer

- GitHub: https://github.com/shivansh-77
- LinkedIn: https://linkedin.com/in/shivansh-bajpai-522965257/

---

## 📄 License

This project is open source and available for learning purposes.

---

⭐ **Star this repo if you found it useful!**
