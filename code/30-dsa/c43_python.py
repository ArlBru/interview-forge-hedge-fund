# Python and data fluency interviewers probe: vectorise, merge safely, stream, type, test
import time
from typing import Iterator
import numpy as np
import pandas as pd

rng = np.random.default_rng(43)
trades = pd.DataFrame({"trade_id": range(200_000), "account_id": rng.integers(0, 50_000, 200_000),
                       "notional": rng.lognormal(7, 1, 200_000)})
accounts = pd.DataFrame({"account_id": range(50_000), "pod": rng.choice(["equity", "macro", "credit", "event"], 50_000)})

t = time.perf_counter(); slow = [p * 1.2 if p > 1000 else p for p in trades.notional]; t_loop = time.perf_counter() - t
t = time.perf_counter(); fast = np.where(trades.notional > 1000, trades.notional * 1.2, trades.notional); t_vec = time.perf_counter() - t
print(f"loop {t_loop * 1e3:.0f} ms vs vectorised {t_vec * 1e3:.1f} ms  (same result: {np.allclose(slow, fast)})")

# Merges: declare the expected cardinality, or a duplicated key silently multiplies rows
merged = trades.merge(accounts, on="account_id", how="left", validate="many_to_one")
summary = merged.groupby("pod", as_index=False).agg(trades=("trade_id", "size"), notional=("notional", "sum"))
print(summary.round(0).to_string(index=False))
try:
    trades.merge(pd.concat([accounts, accounts.head(1)]), on="account_id", validate="many_to_one")
except pd.errors.MergeError as e:
    print("caught duplicate key:", str(e)[:48], "...")

def read_in_batches(n_rows: int, batch: int = 50_000) -> Iterator[pd.DataFrame]:
    """Generators keep memory flat: process a stream without loading it all."""
    for start in range(0, n_rows, batch):
        yield trades.iloc[start:start + batch]
print("streamed total notional matches:", np.isclose(sum(b.notional.sum() for b in read_in_batches(len(trades))), trades.notional.sum()))
