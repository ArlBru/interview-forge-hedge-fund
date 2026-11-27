# Python & data essentials: containers, NumPy vs pandas, and cleaning a market-data extract
import time
import numpy as np
import pandas as pd

# 1. Containers: pick by mutability, ordering, uniqueness and lookup cost
sectors_list = ["tech", "energy", "tech"]          # ordered, mutable, duplicates allowed, O(n) membership
price_key = ("AAPL", "2026-11-27")                   # ordered, IMMUTABLE -> hashable, can be a dict key or set member
sectors_set = set(sectors_list)                     # unordered, unique, O(1) average membership
close_by_key = {price_key: 231.4}               # key -> value, O(1) average lookup, insertion-ordered (3.7+)
big = list(range(1_000_000)); big_set = set(big)
t = time.perf_counter(); 999_999 in big; t_list = time.perf_counter() - t
t = time.perf_counter(); 999_999 in big_set; t_set = time.perf_counter() - t
print(f"membership: list {t_list * 1e3:.2f} ms vs set {t_set * 1e6:.1f} µs | unique sectors {sorted(sectors_set)}")
try:
    {["mutable", "list"]: 1}
except TypeError as e:
    print("lists can't be dict keys:", e)

# 2. NumPy vs pandas: one typed block of numbers vs a labelled table of mixed columns
arr = np.array([[1200.0, 3], [560.0, 1]])         # homogeneous dtype, positional, fast vectorised maths
df = pd.DataFrame({"ticker": ["AAPL", "XOM"], "close": [231.4, 118.2], "sector": ["tech", "energy"]})
print("numpy dtype:", arr.dtype, "| pandas dtypes:", dict(df.dtypes.astype(str)))
print("pandas sits on numpy:", type(df["close"].to_numpy()).__name__)

# 3. Cleaning: missing values, duplicates, outliers
raw = pd.DataFrame({
    "ticker": ["AAA", "BBB", "BBB", "CCC", "DDD", "EEE", "FFF"],
    "updated": pd.to_datetime(["2026-01-02", "2026-01-03", "2026-01-09", "2026-01-04", "2026-01-05", "2026-01-06", "2026-01-07"]),
    "ret_pct": [0.8, 0.5, 0.6, np.nan, 0.9, -40.0, 0.7],
    "volume_m": [3, 10, 10, 7, np.nan, 2, 5]})
# duplicates: same ticker re-sent by a later correction -> keep the latest version per business key
clean = raw.sort_values("updated").drop_duplicates("ticker", keep="last")
# missing: record that it was missing (often informative), then impute with TRAINING statistics
for col in ["ret_pct", "volume_m"]:
    clean[col + "_missing"] = clean[col].isna()
    clean[col] = clean[col].fillna(clean[col].median())
# outliers: flag with the IQR rule. A -40% day may be a real crash (or a missed split), so flag, don't delete
q1, q3 = clean["ret_pct"].quantile([0.25, 0.75]); lo, hi = q1 - 1.5 * (q3 - q1), q3 + 1.5 * (q3 - q1)
clean["ret_outlier"] = ~clean["ret_pct"].between(lo, hi)
print(clean[["ticker", "ret_pct", "ret_pct_missing", "ret_outlier"]].to_string(index=False))
