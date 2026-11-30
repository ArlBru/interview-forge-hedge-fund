[← Chapter 33](33-breadth.md) · [Contents](../README.md#chapters)

# Finale · "Walk me through a project": tell this one

*Asked in: AI Eng · Round 2 · Q1 · Wipro · Round 2 · Q1 · AIMLInterviews · behavioural · Accenture GenAI · R1 · Q7 · Accenture AI/ML · R1 · Q5 · Accenture AI/ML · Deployment round · Bain · R1–R3 · Core-18 · Q18*

> Walk me through an ML project you developed. Explain the problem statement, data preparation, model architecture, loss function, training strategy, and evaluation.

> Walk me through an AI/ML project: architecture, data pipeline, model selection, deployment.

> Bain: explain your projects, the technical decisions you made, one GitHub project end to end, why you built it, and your modelling choices. Draw the end-to-end ML pipeline. Accenture: describe a challenging project issue and its solution.

> **📁 The case file · Finale** · fund stage: **Run & improve**
>
> **The business problem:** "Walk me through a project." You have two minutes and an interviewer who will ask follow-up questions.
>
> **What this chapter builds:** The whole system turned into a clear project story: the risk model and the research assistant, the decisions, the trade-offs, what went wrong, and the measured result, plus answers to the usual behavioural questions.
>
> **Goes in → comes out:** Everything you built → a two-minute story you can defend under questioning
>
> **Why it matters to Optional Stopping:** This is the answer that most often decides the interview.
>
> **Next:** Your interview.
>
> **My update for the tech lead, in plain language:** *This is the whole project as I'd present it in two minutes: the problem, my key decisions and their trade-offs, what went wrong and how we caught it, and the measured result.*

You've just built one. Every chapter was a section of this answer. Swap in your real project and your measured numbers, and keep the skeleton: interviewers score structure, ownership ("I chose… because…") and honesty about what broke.

![Hemingway's iceberg](../art/walkthrough.svg)

> **The muse: Hemingway's iceberg.** Ernest Hemingway called it the theory of omission: "The dignity of movement of an ice-berg is due to only one-eighth of it being above water." A writer who truly knows his subject can leave most of it out, and the reader will feel the weight of what's there. Leave something out because you don't know it, and the hole shows.
>
> **The bridge.** Your project story is the tip of the iceberg: two minutes on the fund's problem, what you built, the trade-offs, the result. Everything else in this course is the seven-eighths underneath, ready for the probe: why a time split with an embargo, why precision at 200, why the interrupt before the order, how you knew it was getting worse. Say little. Know a lot.

![Sketch after The Night Watch](../art/paintings/walkthrough.svg)

> **The painting (add-on): *The Night Watch***, Rembrandt van Rijn, 1642, Rijksmuseum, Amsterdam.
>
> Rembrandt was commissioned to paint a militia company, a group portrait, and refused to line them up. Instead, Captain Frans Banninck Cocq, in black with a red sash, steps forward and gives an order to his lieutenant in gold, and the whole company comes to life around them: muskets loaded, a drum beaten, a flag raised. It's a portrait that tells a story with a clear lead.
>
> **In the picture.** Your project walkthrough should be painted the same way. Not a lineup of tools, but a moment of action: the fund's problem, the decision you made, the trade-off you accepted, what broke and how you knew, the measured result. The team is all there, but the interviewer should see clearly which figure is you, and what you said when it mattered.

| Section            | What to say (the Optional Stopping version)                                                                                                                                                                                                                   | Chapters      |
|--------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|
| Problem            | Business goal, ML framing, success metric. "The risk desk can hedge or cut 200 positions a month at a 1.5% base rate of violent gaps; rank the book so those 200 catch as much gap risk as possible. Success is precision@200 against the old rule of thumb." | Brief         |
| Data pipeline      | Sources, volume, versioned snapshots, point-in-time features, group or time splits, how look-ahead and survivorship bias were prevented                                                                                                                       | 1, 10, 11     |
| Model selection    | Baseline first, candidates, why the winner: logistic regression, then random forest, then LightGBM; a paired comparison with a corrected test                                                                                                                 | 2, 4, 6       |
| Architecture       | Gap-risk model + RAG over filings and legal documents + similar-episode search + an agent with PM and risk approval                                                                                                                                           | 9, 14, 15, 19 |
| Loss               | Weighted binary cross-entropy (scale_pos_weight), and why not MSE or plain accuracy                                                                                                                                                                           | 3, 5          |
| Training strategy  | Time-based train/validation/test, early stopping on validation PR-AUC, tuning, seeds, experiment tracking                                                                                                                                                     | 1, 2          |
| Evaluation         | PR-AUC to compare, precision@200 to operate, calibration, segment checks, then an A/B or shadow run                                                                                                                                                           | 5, 6, 17      |
| Deployment         | FastAPI + Docker, latency targets, batching, monitoring, rollback                                                                                                                                                                                             | 20, 21        |
| Impact and lessons | Measured result, what broke (the hours-for-days bug), what you'd do differently                                                                                                                                                                               | 21            |

### The deep-dive kit

**Justifying decisions: keep a decision log.** For every major choice, be ready with five lines: the options considered, the criteria (accuracy, latency, cost, explainability, team skills), the choice, the evidence (a number from an experiment), and *what would change your mind*. That last line is what makes it a trade-off rather than a preference.

**Walking through a GitHub project**, in this order: the problem and who it's for (README first line), a one-diagram architecture, data flow from input to output, the two or three hardest technical decisions, how you tested it (unit tests, evaluation set, CI), results against a baseline, known limits, and what's next. Keep the repo itself interview-ready: a clear README with a diagram, pinned dependencies, a one-command run, and tests.

**Drawing the end-to-end pipeline** (practise until you can draw it in 90 seconds):

#### Offline

**Sources**DB, events, docs

**Ingest**Versioned snapshots

**Features**Point-in-time, feature store

**Train**Tracked, seeded

**Evaluate**Frozen harness

**Registry**Model + data hash

#### Online

**Request**

**Online features**

**Model service**FastAPI, Docker, K8s

**Decision**Threshold, rules, human

**Log**Inputs, outputs, version

#### Feedback loop

**Labels mature**

**Monitor**Drift, quality, cost

**Retrain trigger**

**Shadow, canary**

**The GenAI version of the story** (Accenture GenAI R1 Q7, AI/ML R1 Q5): "Analysts spent 20 minutes per question digging through 10-Ks, broker research and ISDA schedules. I built a RAG assistant: layout-aware parsing with stitched tables, structure-aware chunks, hybrid retrieval plus a cross-encoder, cited answers with abstention, information barriers enforced at retrieval, and a LangGraph agent that pauses for PM and risk approval before any order. I evaluated it with a 300-question golden set, tracking recall@k, faithfulness and citation accuracy in CI. The hardest problem was answer quality dropping in 10-K season. I traced it to last year's filings crowding the reranker, and fixed it with fiscal-year metadata and deduplication. Then I measured time saved per research question against the old process."

**"A challenging issue and its solution"** (STAR: situation, task, action, result): use the Monday the accuracy fell (Chapter 27). An upstream release sent hours instead of days. You found it with segment-level drift tests, rolled back, fixed the pipeline, and added a range test so it couldn't recur. Close with the lesson: monitoring by segment, not just in aggregate.

### The code: the training loop you describe

```python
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
```

📄 [`code/99-finale/c12_project.py`](../code/99-finale/c12_project.py). Output when run:

    base rate 1.456%   PR-AUC 0.209
    precision@200: 27.00%  (random hedging: 1.46%)

Synthetic data, so these are not results to claim. In your answer, quote what you actually measured, and say what it was compared against.

### ⚖️ The trade-off card

**Why this**

A fixed outline (problem, data, model, how it learns, testing, launch, business impact) keeps a two-minute answer complete and gives the interviewer natural follow-up points.

**Where it breaks**

- Listing tools instead of decisions.
- Saying 'we' without saying what you did.
- Numbers with nothing to compare them to.
- Hiding what went wrong, which is usually the most convincing part.

**How you'd know it's getting worse**

- Rehearse with a timer: two minutes for the overview, five minutes on any part.
- If you can't name the trade-off behind a choice, re-read that chapter.

#### ⚙️ The technical version, for the interview

**Why this**

A fixed skeleton (problem, data, model, loss, training, evaluation, deployment, impact) keeps a two-minute answer complete and gives the interviewer hooks for follow-ups.

**Where it breaks**

- Listing tools instead of decisions.
- "We" with no "I".
- Numbers with no baseline.
- Hiding the failure. The failure story is usually the most convincing part.

**How you'd know it's getting worse**

- Rehearse with a timer: two minutes for the overview, and five-minute deep dives on any section.
- If you can't name the trade-off for a choice, that's the chapter to re-read.

### The behavioural round: stories, not adjectives

Prepare six to eight stories from real work in **STAR** form (situation, task, action, result), each tagged with what it proves (ownership, conflict, failure, influence, delivery under pressure). Most questions are answered by re-angling one of them. Keep each to about two minutes, with "I" for your actions and a number in the result.

| Question                                                                | What a strong answer contains                                                                                                                                         |
|-------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Tell me about yourself.                                                 | Ninety seconds: present role → the thread of past roles that leads here → why this role is the next step. End on what you want to build.                              |
| Describe your internships and previous project experience. (Bain R1 Q4) | Two or three experiences, each in one line of context + one decision you owned + one result. Point to the one you'd like to deep-dive and set up that conversation.   |
| What's your proudest project?                                           | The iceberg above: a hard problem, a decision with a trade-off, the thing that broke, a measured result.                                                              |
| Why do you want to work here?                                           | Their specific problem (read the job description: Stripe's adversarial fraud, Apple's on-device scale), how your experience maps to it, and what you want to learn.   |
| How do you manage projects under pressure?                              | Scope cuts made explicit, risks surfaced early, a simple version shipped first, stakeholders updated before they ask.                                                 |
| Explaining technical challenges to non-technical stakeholders?          | Lead with the decision and its business impact, use one analogy (this course's muses are practice), show the trade-off as options with costs, never hide uncertainty. |
| A conflict with a team member.                                          | Disagree on substance not people, seek the data that would settle it, commit once decided, and say what you learned about the other view.                             |
| A time you made a mistake.                                              | A real one, owned without excuses, the fix, and the change you made so it can't recur (the range test in Chapter 27 is a model answer).                               |
| How do you stay up to date in ML?                                       | A deliberate, small system: a few sources, release notes of the tools you use, and reproducing one idea a month on real data.                                         |

### 🎤 Say it in the room

> "The problem: the risk desk could hedge or cut 200 positions a month, about 1.5% of earnings events produced a violent gap against us, and the choice of what to hedge was mostly gut feel. I framed it as ranking, with success measured as precision at 200. Data: a million historical earnings events as versioned, point-in-time snapshots, a universe that included delisted companies, and a time-based split with an embargo so we never trained on the future. I started with logistic regression, then a random forest, then LightGBM. LightGBM won in a paired, repeated cross-validation with a corrected t-test. Loss was weighted binary cross-entropy for the imbalance, with early stopping on validation PR-AUC. We evaluated on a later earnings season, chose the threshold at risk-desk capacity, then shadow-ran it for a quarter before going live. It ships as a FastAPI service in Docker with drift monitoring, which paid off when a data vendor started sending implied volatility in basis points instead of percent. We caught it by exchange, fixed the pipeline and added a range test. If I did it again, I'd build the golden evaluation sets on day one."

**A(rl)I-math · Interview Forge, hedge-fund edition**, taught by Arli Bru. Optional Stopping Capital and all its data are fictional, and nothing here is investment advice. Code samples were run with Python 3.13, scikit-learn, LightGBM, XGBoost, LangGraph, FastAPI and pdfplumber; outputs are shown under each file. The [insurance edition](https://github.com/ArlBru/interview-forge) tells the same course through a reinsurer's claims problem.

Before every answer, three questions: why this, where does it break, and how would I know it's getting worse?

---
[← Chapter 33](33-breadth.md) · [Contents](../README.md#chapters)
