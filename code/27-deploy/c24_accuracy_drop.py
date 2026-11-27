# Accuracy dropped. Is it the data (P(x)), the world (P(y|x)), or our own pipeline?
import numpy as np
import pandas as pd
from scipy.stats import ks_2samp
rng = np.random.default_rng(24)

def batch(n, broken_feed=False):
    df = pd.DataFrame({"exchange": rng.choice(["NYSE", "NASDAQ", "LSE"], n),
                       "short_interest": rng.lognormal(1, 1, n), "implied_vol": rng.exponential(20, n)})
    df["label"] = rng.random(n) < 1 / (1 + np.exp(-(-4 + 0.08 * df.implied_vol)))
    if broken_feed:   # a vendor release started sending BASIS POINTS for LSE names
        m = df.exchange == "LSE"
        df.loc[m, "implied_vol"] *= 100   # 25% became 2,500 bps
    return df

predict = lambda d: (1 / (1 + np.exp(-(-4 + 0.08 * d.implied_vol)))) > 0.5
ref, cur = batch(20_000), batch(20_000, broken_feed=True)

# 1. Is the drop real? Same metric code, enough labels, labels already matured?
for name, d in [("last month", ref), ("this week", cur)]:
    print(f"{name:>10}: accuracy {np.mean(predict(d) == d.label):.3f}  n={len(d):,}")

# 2. Which inputs moved? KS test per numeric feature
for col in ["short_interest", "implied_vol"]:
    stat, p = ks_2samp(ref[col], cur[col])
    print(f"KS {col:>15}: D={stat:.3f}  {'DRIFT' if stat > 0.1 else 'stable'}")

# 3. Where? Slice the error by segment
seg = cur.assign(ok=predict(cur) == cur.label).groupby("exchange").ok.mean()
print("accuracy by exchange:", seg.round(3).to_dict())

# 4. Same feature, online vs offline: a training-serving skew check
print("median implied_vol by exchange:",
      cur.groupby("exchange").implied_vol.median().round(1).to_dict())
