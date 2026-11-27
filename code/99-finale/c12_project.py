# Finale: the training loop you describe in the project walkthrough
import warnings
import numpy as np
warnings.filterwarnings("ignore", category=FutureWarning)
warnings.filterwarnings("ignore", message=".*eval_set.*")
import pandas as pd
import lightgbm as lgb
from sklearn.metrics import average_precision_score

rng = np.random.default_rng(12)
n = 60_000
df = pd.DataFrame({
    "event_date": pd.date_range("2023-01-01", periods=n, freq="15min"),
    "market_cap": rng.lognormal(8, 1, n),
    "implied_vol": rng.exponential(20, n),
    "guidance_cuts": rng.poisson(1, n),
})
logit = -5.5 + 0.0004 * df.implied_vol ** 2 + 0.5 * df.guidance_cuts
df["gapped"] = rng.random(n) < 1 / (1 + np.exp(-logit))

# Time-based split: train on the past, validate on the next month, test on the one after
cut1, cut2 = df.event_date.quantile([0.7, 0.85])
tr, va, te = df[df.event_date < cut1], df[df.event_date.between(cut1, cut2)], df[df.event_date > cut2]
feats = ["market_cap", "implied_vol", "guidance_cuts"]

model = lgb.LGBMClassifier(n_estimators=2_000, learning_rate=0.03, num_leaves=31,
                           scale_pos_weight=(~tr.gapped).sum() / tr.gapped.sum(),
                           random_state=0, verbose=-1)
model.fit(tr[feats], tr.gapped, eval_set=[(va[feats], va.gapped)],
          eval_metric="average_precision",
          callbacks=[lgb.early_stopping(100, verbose=False)])
s = model.predict_proba(te[feats])[:, 1]

# The business metric: the risk desk can hedge 200 positions a month. How many really gap?
k = 200
top = np.argsort(-s)[:k]
print(f"base rate {te.gapped.mean():.3%}   PR-AUC {average_precision_score(te.gapped, s):.3f}")
print(f"precision@{k}: {te.gapped.values[top].mean():.2%}  (random hedging: {te.gapped.mean():.2%})")
