
# Configuration for thresholds and anomaly logic

# Rolling window size for mean/std
ROLLING_WINDOW_DAYS = 7

# Minimum number of days required to compute rolling statistics
MIN_ROLLING_DAYS = 3

# Percentage deviation vs rolling mean to consider as anomaly
# e.g., 0.5 = 50% deviation
ANOMALY_PCT_THRESHOLD = 0.5

# Z-score thresholds for severity levels
Z_SCORE_LOW = 1.0
Z_SCORE_MEDIUM = 1.5
Z_SCORE_HIGH = 2.0
Z_SCORE_CRITICAL = 3.0

# Maximum allowed consecutive missing days before flagging 'Missing' anomaly
MISSING_DAYS_THRESHOLD = 3
