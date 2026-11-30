[← Prelude](00-prelude.md) · [Contents](../README.md#chapters) · [Chapter 2 →](02-bias.md)

# Chapter 1 · Same notebook, two analysts, two different answers

*Asked in: AI Eng · Round 2 · Q3 · Core-18 · Q6 · Core-18 · Q7 · Core-18 · Q17*

> Given a dataset containing millions of records, how would you build an ML training and evaluation pipeline that supports experimentation and reproducibility?

> Why do we split data into training, validation and test sets? What is data leakage, and how can it affect model performance? How would you version datasets, models and experiments?

> **📁 The case file · Chapter 1** · fund stage: **Ingest**
>
> **The business problem:** Two quantitative analysts ran the same study on the same market data and got different answers, because the database had quietly changed overnight.
>
> **What this chapter builds:** A controlled data process: each dataset is saved as a fixed, dated copy; it includes companies that later went bust or were delisted, not just today's survivors; and only information that was actually available on each date is used, never figures that were corrected later.
>
> **Goes in → comes out:** Raw prices, company figures and positions → one trusted, repeatable dataset
>
> **Why it matters to Optional Stopping:** Back-tests can be repeated and audited, and they don't look better than reality by using hindsight.
>
> **Next:** Chapter 2: the first model.
>
> **My update for the tech lead, in plain language:** *I've fixed the data so every result can be reproduced: each dataset is saved as a dated copy, and the company is kept on one side of the train/test split only. I chose this over working from the live database because the live data changes overnight and made our two earlier results disagree. The cost is extra storage, so I need a decision on how long we keep old copies.*

In week one, two quants ran "the same" notebook and got ROC-AUCs of 0.81 and 0.77. The culprits were boring, as they always are. One query read a table called `prices_latest` that had been restated overnight. One `df.sample()` had no seed. And one split was random, so earnings events from the same company sat on both sides of it, and so did days from the same market crash. Nothing was wrong with either model. The *pipeline* wasn't reproducible, so neither number meant anything.

![Wald and the bullet-holed bombers](../art/pipeline.svg)

> **The muse: Wald and the bullet-holed bombers.** During the Second World War, the US military counted bullet holes on bombers returning from missions and proposed adding armour where the holes clustered: wings and fuselage. The statistician Abraham Wald pointed out that they were looking only at the planes that came back. Planes hit in the engines didn't return to be counted. The armour belonged where the holes *weren't*.
>
> **The bridge.** A price database that only contains today's listed companies is the returning bombers. The firms that went bust, were delisted or were taken over have quietly vanished, so every backtest looks braver and safer than reality. A point-in-time pipeline keeps the planes that didn't come home: the full historical universe, with fundamentals as they were first reported, not as they were later restated.

![Sketch after The Moneylender and His Wife](../art/paintings/pipeline.svg)

> **The painting (add-on): *The Moneylender and His Wife***, Quentin Matsys, 1514, Louvre, Paris.
>
> In Matsys's panel a moneylender weighs coins on a tiny balance, one by one. His wife turns the pages of a prayer book but her eyes have drifted to the gold. On the table a small convex mirror reflects a window and a figure outside, a second record of the room at that instant.
>
> **In the picture.** The balance is a pipeline that checks its inputs, every coin, every row. The mirror is the snapshot: a frozen view of the data at one moment, with a hash as its signature, so the next quant who asks "what did we train on?" gets the same answer. The wife's wandering eye is the warning: attention drifts to the shiny number unless the process is fixed in advance.

### The maths: make every random choice a function

Reproducibility means each run is a pure function of its inputs: `result = f(data version, code version, config, seed, environment)`. Change one, and you know what changed. The split is the classic place this goes wrong, so make it deterministic by hashing a stable ID:

    split(id) = train if H(id) mod 100 < 80 else test

*The same ticker lands in the same split on every machine, forever, and new events don't reshuffle old ones.*

Hash on the right key. If one company has many earnings events, hash the *ticker* (a group split), or the model learns the company rather than the pattern. In markets you're nearly always predicting the future, so split by time: train on the past, validate on the next period, test on the one after that, with a gap (an embargo) between them so overlapping return windows can't leak across.

### The pipeline, stage by stage

- **Versioned data.** Immutable snapshots (Delta Lake, Iceberg, DVC, or dated Parquet partitions). Never "latest". Log a hash of the snapshot with every run.
- **Scalable processing.** Columnar Parquet, Spark or Polars for feature builds, and streaming batches into training instead of loading everything into memory. Iterate on a fixed 5% sample, then run on the full data.
- **Point-in-time features.** Each feature uses only what was known at that moment: fundamentals as first reported, not as later restated, and a universe that includes the companies that later went bust (no survivorship bias). Most "too good to be true" backtests are leaking the future.
- **Config as code.** One typed config (Hydra, Pydantic, a dataclass). Seeds set everywhere. The environment pinned with a lockfile and a container image.
- **Experiment tracking.** MLflow or Weights & Biases logs parameters, metrics, artefacts, git SHA and data hash. A run you can't find didn't happen.
- **A frozen evaluation harness.** One test set and one metric module that everybody imports. Touch the test set once per decision, not once per idea.
- **Orchestration and registry.** Airflow, Dagster or Kubeflow runs the steps. A model registry records which run became which deployed model.

### The code

```python
# Chapter 1: a reproducible pipeline for millions of rows
import hashlib, json, random
from dataclasses import dataclass, asdict
import numpy as np
import pandas as pd

@dataclass(frozen=True)
class Config:
    data_version: str = "prices_pit_2026_11_01"   # immutable snapshot, never "latest"
    seed: int = 42
    train_pct: int = 80
    model: str = "lightgbm"
    learning_rate: float = 0.05

def seed_everything(seed):
    random.seed(seed); np.random.seed(seed)    # + torch.manual_seed(seed) if used

def bucket(ticker_event: str) -> int:
    """Deterministic 0-99 bucket: same id -> same split, on any machine, forever."""
    return int(hashlib.md5(ticker_event.encode()).hexdigest(), 16) % 100

def split(df, cfg):
    b = df["ticker_event"].map(bucket)
    return df[b < cfg.train_pct], df[b >= cfg.train_pct]

def run_id(cfg):
    """Same config -> same id. The experiment is its own fingerprint."""
    return hashlib.sha1(json.dumps(asdict(cfg), sort_keys=True).encode()).hexdigest()[:10]

cfg = Config()
seed_everything(cfg.seed)
df = pd.DataFrame({"ticker_event": [f"EVT-{i:07d}" for i in range(1_000_000)]})
train, test = split(df, cfg)
print(f"run {run_id(cfg)}: train={len(train):,} test={len(test):,}")
print("stable across runs:", bucket("EVT-0000042") == bucket("EVT-0000042"))

# At real scale: stream Parquet in batches instead of loading everything
# import pyarrow.dataset as ds
# for batch in ds.dataset("s3://research/v=2026_11_01/").to_batches(batch_size=500_000):
#     process(batch.to_pandas())
# Log cfg, run_id, data hash, git commit and metrics to MLflow / W&B on every run.
```

📄 [`code/01-pipeline/c01_pipeline.py`](../code/01-pipeline/c01_pipeline.py). Output when run:

    run 70346bf7d7: train=799,077 test=200,923
    stable across runs: True

### ⚖️ The trade-off card

**Why this**

Saving fixed, dated copies of the data and splitting it by a stable rule makes any result reproducible months later, at very little cost.

**Where it breaks**

- Some computer hardware gives slightly different results on each run, so report an average over a few runs.
- Splitting by the wrong rule lets the same company appear on both sides of the test.
- Saved copies take storage, so agree how long to keep them.

**How you'd know it's getting worse**

- Re-running an old model's set-up should reproduce its result; make that an automatic check.
- The data used to train and the data used to test are compared every time.
- An alert fires if anyone trains a model without recording exactly which data it used.

#### ⚙️ The technical version, for the interview

**Why this**

Hash splits and immutable snapshots make any result reproducible months later, and they cost almost nothing next to a random split on a mutable table.

**Where it breaks**

- GPU kernels can be non-deterministic, so report the mean over a few seeds.
- A hash on the wrong key leaks across groups.
- Snapshots cost storage, so set a retention policy.

**How you'd know it's getting worse**

- Re-running a registered model's config reproduces its metric within tolerance. Make that a CI test.
- Train/test feature distributions are compared on every run.
- Alert when a run is logged without a data hash.

### 🎤 Say it in the room

> "I treat every result as a function of five things: data version, code version, config, seed and environment. All five are pinned and logged. Data is immutable snapshots in Parquet, processed with Spark or Polars and streamed in batches. Splits are deterministic hashes on the right entity, or time-based when the task is forecasting, and features are built point-in-time so nothing leaks from the future. Every run goes to MLflow with its git SHA and data hash, and everyone evaluates through one frozen harness. The test I'd add to CI: re-run a registered model's config and check we get its number back."

### Follow-ups they'll ask

The data doesn't fit in memory. What then?  
Stream it. Use Parquet row groups or a PyArrow dataset in batches, do out-of-core feature builds in Spark, Polars lazy frames or DuckDB, and use models that train incrementally or on distributed workers (LightGBM and XGBoost both have distributed modes). For iteration, a stratified fixed sample is usually enough.

How do you stop leakage?  
Group or time splits, point-in-time joins, fitting scalers and encoders on train only (inside a Pipeline), and a smell test: if one feature alone gives near-perfect AUC, it's probably the answer in disguise.

What is data leakage, and how does it hurt?  
Information available at training time that won't exist at prediction time: a "later delisted" flag, restated earnings that came out months afterwards, statistics computed on the whole dataset, or the same company (or the same crash) on both sides of a split. Validation scores look superb, and production performance collapses. Prevent it with time or group splits, point-in-time features, preprocessing fitted inside each training fold, and suspicion of any single feature that's "too good".

How do you version datasets, models and experiments?  
Data: immutable snapshots with a content hash (DVC, Delta or Iceberg, dated partitions). Code: git. Experiments: a tracker (MLflow, W&B) logging parameters, metrics, artefacts, git SHA and data hash per run. Models: a registry with stages (staging, production) linking each model to the run and data that produced it. Prompts and retrieval configs are versioned like code (Chapter 27).

Why not just random_state=42 on train_test_split?  
That works until the data changes. Add one row and every assignment can move. A hash of the ID keeps old rows where they were.

---
[← Prelude](00-prelude.md) · [Contents](../README.md#chapters) · [Chapter 2 →](02-bias.md)
