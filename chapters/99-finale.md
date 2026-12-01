[← Chapter 33](33-breadth.md) · [Contents](../README.md#chapters)

# Finale · "Walk me through a project": tell this one

*Asked in: AI Eng · Round 2 · Q1 · Wipro · Round 2 · Q1 · AIMLInterviews · behavioural · Accenture GenAI · R1 · Q7 · Accenture AI/ML · R1 · Q5 · round · Bain · R1–R3 · Core-18 · Q18*

> Walk me through an ML project you developed. Explain the problem statement, data preparation, model architecture, [loss function](glossary.md#g-loss "The rule that tells a model, during training, how bad each of its mistakes was. Training means adjusting the model to make this number smaller."), training strategy, and evaluation.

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

New words in this chapter, explained in the glossary:[Deployment, container and Docker](glossary.md#g-deploy)[Loss function (scoring the model's mistakes)](glossary.md#g-loss)[Class imbalance (rare events)](glossary.md#g-imbalance)[Short interest and gap risk](glossary.md#g-shortinterest)[Precision and recall](glossary.md#g-precrec)[Dataset and snapshot](glossary.md#g-dataset)[Feature](glossary.md#g-feature)[Look-ahead bias](glossary.md#g-lookahead)[Survivorship bias](glossary.md#g-survivorship)[Bias and variance](glossary.md#g-biasvar)[Logistic regression, ridge and lasso](glossary.md#g-lr)[Decision trees, random forests and gradient boosting](glossary.md#g-trees)[Retrieval-augmented generation (RAG)](glossary.md#g-rag)[AI agent, tools and human-in-the-loop](glossary.md#g-agent)[Long/short, multi-strategy and portfolio manager (PM)](glossary.md#g-msci)[Oversampling (SMOTE), class weights and focal loss](glossary.md#g-smote)[Accuracy, and why it misleads on rare events](glossary.md#g-accuracy)[Training, validation and test data](glossary.md#g-split)[Early stopping](glossary.md#g-earlystop)[ROC-AUC and PR-AUC](glossary.md#g-auc)[Calibration](glossary.md#g-calibration)[A/B test and shadow mode](glossary.md#g-abtest)[Latency](glossary.md#g-latency)[Batching](glossary.md#g-batching)[Monitoring and alerts](glossary.md#g-monitoring)[Rollback, blue-green and canary releases](glossary.md#g-rollback)[Market impact and implementation shortfall](glossary.md#g-impact)[CI/CD, tests and regression suites](glossary.md#g-cicd)[Feature store and training-serving skew](glossary.md#g-featurestore)[Context engineering and harness](glossary.md#g-contexteng)[Hashing](glossary.md#g-hashing)[Kubernetes, autoscaling and replicas](glossary.md#g-k8s)[Probability score and threshold (cut-off)](glossary.md#g-score)[Label (outcome)](glossary.md#g-label)[Drift](glossary.md#g-drift)[Retraining](glossary.md#g-retrain)[Results announcement, 10-K and broker research](glossary.md#g-earnings)[ISDA agreement](glossary.md#g-isda)[Parsing](glossary.md#g-parse)[Chunking](glossary.md#g-chunk)[Search by meaning and keyword search (hybrid search)](glossary.md#g-semantic)[Cross-encoder and bi-encoder (two towers)](glossary.md#g-crossenc)[Information barrier](glossary.md#g-barrier)[LangChain, LangGraph and LCEL](glossary.md#g-langgraph)[Golden set (evaluation set)](glossary.md#g-golden)[Faithfulness and LLM-as-judge](glossary.md#g-faithful)[Reranker and top-k](glossary.md#g-rerank)[Threads, processes and the GIL](glossary.md#g-threads)[Classification and regression](glossary.md#g-classreg)[Cross-validation](glossary.md#g-crossval)[McNemar's test, corrected t-test and bootstrap](glossary.md#g-mcnemar)[Implied volatility and basis points](glossary.md#g-impliedvol)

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

| Section                                                                                                                                                                                                                                               | What to say (the Optional Stopping version)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | Chapters      |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|
| Problem                                                                                                                                                                                                                                               | Business goal, ML framing, success metric. "The risk desk can hedge or cut 200 positions a month at a 1.5% [base rate](glossary.md#g-imbalance "When one outcome is far rarer than the other, which is true of fraud, failures and market shocks.") of violent gaps; rank the book so those 200 catch as much [gap risk](glossary.md#g-shortinterest "Short interest is how many investors are betting a stock will fall. Gap risk is the risk that a price jumps sharply overnight, for example after results, with no chance to sell in between.") as possible. Success is [precision@200](glossary.md#g-precrec "Precision: of the cases we flagged, how many were real. Recall: of all the real cases, how many we flagged.") against the old rule of thumb."                                                                                                                                                                                                                                                          | Brief         |
| Data pipeline                                                                                                                                                                                                                                         | Sources, volume, versioned [snapshots](glossary.md#g-dataset "A dataset is a table of past records the computer learns from. A snapshot is a copy of that table frozen at one moment, saved with its date, so it can never change afterwards."), point-in-time [features](glossary.md#g-feature "One piece of information about each case that the model can use, such as an amount, a date or a count. A model's inputs are its features."), group or time splits, how [look-ahead](glossary.md#g-lookahead "A form of data leakage in investing: a back-test accidentally uses information that wasn't yet available on the date of the decision.") and [survivorship](glossary.md#g-survivorship "Drawing conclusions only from the cases that survived, because the failures dropped out of the data.") [bias](glossary.md#g-biasvar "Two opposite ways a model can be wrong. High bias: too simple, missing real patterns. High variance: too sensitive, chasing noise. Good models balance the two.") were prevented | 1, 10, 11     |
| Model selection                                                                                                                                                                                                                                       | Baseline first, candidates, why the winner: [logistic regression](glossary.md#g-lr "Logistic regression is the classic simple model for yes/no outcomes. Ridge (L2) and lasso (L1) are versions that penalise large weights to avoid overfitting; lasso can switch unhelpful features off entirely. Huber is a version that isn't thrown by extreme values."), then [random forest](glossary.md#g-trees "A decision tree is a flowchart of yes/no questions learned from data. A random forest averages hundreds of trees built slightly differently. Gradient boosting builds trees one after another, each correcting the previous ones' mistakes."), then LightGBM; a paired comparison with a corrected test                                                                                                                                                                                                                                                                                                           | 2, 4, 6       |
| Architecture                                                                                                                                                                                                                                          | Gap-risk model + [RAG](glossary.md#g-rag "A way of answering questions where the system first retrieves the relevant passages from your own documents, then the AI writes an answer using only those, with references.") over filings and legal documents + similar-episode search + an [agent](glossary.md#g-agent "An AI agent is an AI system that carries out steps on its own, using tools such as search or databases. Human-in-the-loop means a person must approve certain steps before they happen.") with [PM](glossary.md#g-msci "A long/short fund buys some stocks (long) and bets against others (short). A multi-strategy fund runs many independent teams (pods), each led by a portfolio manager (PM), sharing one risk desk.") and risk approval                                                                                                                                                                                                                                                         | 9, 14, 15, 19 |
| Loss                                                                                                                                                                                                                                                  | [Weighted binary cross-entropy](glossary.md#g-smote "Ways to stop a model ignoring rare cases: create extra synthetic rare examples (SMOTE), give rare cases more weight in training (class weights), or focus training on the hard cases (focal loss).") (scale_pos_weight), and why not MSE or plain [accuracy](glossary.md#g-accuracy "Accuracy is the share of all predictions that were right. When the event is rare, a model that always says 'no' scores very high accuracy and is useless.")                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | 3, 5          |
| Training strategy                                                                                                                                                                                                                                     | Time-based train/[validation](glossary.md#g-split "Past data is divided into three parts: one to learn from (training), one to tune settings on (validation), and one kept locked away to give an honest final score (test).")/test, [early stopping](glossary.md#g-earlystop "Stopping training when performance on the validation data stops improving, before the model starts memorising.") on validation [PR-AUC](glossary.md#g-auc "Single-number summaries of how well a model ranks cases, across every possible cut-off. ROC-AUC: the chance a random real case scores above a random non-case. PR-AUC: summarises precision and recall together and is more informative when the cases are rare."), tuning, seeds, experiment tracking                                                                                                                                                                                                                                                                           | 1, 2          |
| Evaluation                                                                                                                                                                                                                                            | PR-AUC to compare, precision@200 to operate, [calibration](glossary.md#g-calibration "Whether a model's probabilities can be taken literally: of all the cases it calls 20% likely, do about 20% happen?"), segment checks, then an [A/B](glossary.md#g-abtest "An A/B test runs the old and new versions side by side on real traffic and compares outcomes. Shadow mode runs the new version silently alongside the old one, without acting on its answers.") or shadow run                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | 5, 6, 17      |
| Deployment                                                                                                                                                                                                                                            | FastAPI + Docker, [latency](glossary.md#g-latency "How long one request takes, from asking to getting the answer.") targets, [batching](glossary.md#g-batching "Processing several requests together instead of one at a time, which uses the hardware more efficiently."), [monitoring](glossary.md#g-monitoring "Continuously measuring a live system, its inputs and its results, with alerts when something moves outside the normal range."), [rollback](glossary.md#g-rollback "Safe ways to release changes. A canary sends a small share of traffic to the new version first. Blue-green keeps the old version running alongside so traffic can switch back instantly. A rollback returns to the previous version.")                                                                                                                                                                                                                                                                                               | 20, 21        |
| [Impact](glossary.md#g-impact "Market impact is how much your own buying or selling moves the price against you. Implementation shortfall is the total cost of carrying out a trade, compared with the price when you decided to trade.") and lessons | Measured result, what broke (the hours-for-days bug), what you'd do differently                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | 21            |

### The deep-dive kit

> **💡 In plain words**
>
> Preparation for being questioned in depth about your own project. **Keep a decision log:** for every big choice, five lines: the options, the criteria (accuracy, speed, cost, explainability, team skills), the choice, the evidence, and *what would make you change your mind*. That last line turns a preference into a trade-off. **Walking through code:** the problem and who it's for, one architecture diagram, how data flows, the two or three hardest decisions, how it's tested, results against a baseline, limits and next steps. **Drawing the pipeline**: practise sketching it end to end from memory.

**Justifying decisions: keep a decision log.** For every major choice, be ready with five lines: the options considered, the criteria (accuracy, latency, cost, explainability, team skills), the choice, the evidence (a number from an experiment), and *what would change your mind*. That last line is what makes it a trade-off rather than a preference.

**Walking through a GitHub project**, in this order: the problem and who it's for (README first line), a one-diagram architecture, data flow from input to output, the two or three hardest technical decisions, how you tested it ([unit tests](glossary.md#g-cicd "CI (continuous integration) automatically runs tests every time code changes; CD (continuous delivery) automatically releases changes that pass. A regression suite checks that things that used to work still do."), evaluation set, CI), results against a baseline, known limits, and what's next. Keep the repo itself interview-ready: a clear README with a diagram, pinned dependencies, a one-command run, and tests.

**Drawing the end-to-end pipeline** (practise until you can draw it in 90 seconds):

#### Offline

**Sources**DB, events, docs

**Ingest**Versioned snapshots

**Features**Point-in-time, [feature store](glossary.md#g-featurestore "A feature store computes and stores model inputs once, so training and the live system use exactly the same values. Training-serving skew is when they differ, so the live model sees different inputs from what it learned on.")

**Train**Tracked, seeded

**Evaluate**Frozen [harness](glossary.md#g-contexteng "Context engineering is deciding exactly what goes into the AI's input at each step: instructions, retrieved documents, tool results, memory. The harness is all the surrounding code that manages this, plus tools, permissions, retries and logging.")

**Registry**Model + data [hash](glossary.md#g-hashing "A hash function turns any data into a short fixed code; the same input always gives the same code, and any change gives a different one. Used for consistent splits and to fingerprint datasets.")

#### Online

**Request**

**Online features**

**Model service**FastAPI, Docker, [K8s](glossary.md#g-k8s "Kubernetes runs many copies (replicas) of a service across machines and restarts them if they fail. Autoscaling adds or removes copies as traffic changes. A load balancer shares requests between copies. A cold start is the delay while a new copy starts up.")

**Decision**[Threshold](glossary.md#g-score "Most models output a score between 0 and 1, roughly the chance of the event. A threshold is the cut-off above which we act on it."), rules, human

**Log**Inputs, outputs, version

#### Feedback loop

**[Labels](glossary.md#g-label "The answer we want the model to predict, recorded for past cases: what actually happened.") mature**

**Monitor**[Drift](glossary.md#g-drift "When the data coming into a live model gradually (or suddenly) differs from the data it was trained on, so its predictions become less reliable."), quality, cost

**[Retrain](glossary.md#g-retrain "Training a model again on more recent data so it keeps up with a changing world.") trigger**

**Shadow, canary**

**The GenAI version of the story** (Accenture GenAI R1 Q7, AI/ML R1 Q5): "Analysts spent 20 minutes per question digging through [10-Ks](glossary.md#g-earnings "Listed companies report results every quarter, usually with a call where management answers analysts' questions. A 10-K is a US company's detailed annual report. Broker research is analysis written by banks about companies."), broker research and [ISDA](glossary.md#g-isda "The standard legal contract between a fund and a bank for trading derivatives. Its schedule sets conditions, such as when the bank may end all the trades.") schedules. I built a RAG assistant: layout-aware [parsing](glossary.md#g-parse "Reading a document's structure correctly: which parts are headings, paragraphs, tables and figures, and in what order.") with stitched tables, structure-aware [chunks](glossary.md#g-chunk "Cutting long documents into smaller passages so the right piece can be found and handed to the AI."), [hybrid retrieval](glossary.md#g-semantic "Search by meaning finds text that says the same thing in different words. Keyword search finds exact words and codes. Hybrid search runs both and combines the results.") plus a [cross-encoder](glossary.md#g-crossenc "Two ways to compare a question with a document. A bi-encoder (two towers) turns each into numbers separately and compares the numbers, which is fast enough for millions of documents. A cross-encoder reads the question and document together, which is far more accurate but too slow for more than a shortlist."), cited answers with abstention, [information barriers](glossary.md#g-barrier "Rules and systems that stop confidential, price-sensitive information reaching people who must not use it to trade.") enforced at retrieval, and a [LangGraph](glossary.md#g-langgraph "Popular open-source toolkits for building AI applications. LangChain links prompts, models and tools together (LCEL is its shorthand for chaining steps). LangGraph builds agents as explicit flowcharts with saved state, pauses and resumes.") agent that pauses for PM and risk approval before any order. I evaluated it with a 300-question [golden set](glossary.md#g-golden "A fixed collection of test questions with known correct answers, used to measure an AI system every time something changes."), tracking recall@k, [faithfulness](glossary.md#g-faithful "Faithfulness measures whether an answer sticks to what its sources say. An LLM judge is a language model used to grade answers automatically, checked against human grading.") and citation accuracy in CI. The hardest problem was answer quality dropping in 10-K season. I traced it to last year's filings crowding the [reranker](glossary.md#g-rerank "Top-k means keeping only the k best search results. A reranker is a second, more careful step that re-orders a shortlist so the best results really are at the top."), and fixed it with fiscal-year metadata and deduplication. Then I measured time saved per research question against the old process."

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

> **💡 In plain words**
>
> Prepare six to eight true stories from your work, each told as **situation, task, action, result** (STAR) and tagged with what it shows: ownership, handling conflict, recovering from failure, influencing others, delivering under pressure. Most behavioural questions can be answered by re-angling one of these stories. Keep each to about two minutes, say "I" for what you did, and end with a number. The table gives, for each common question, what a strong answer contains.

Prepare six to eight stories from real work in **STAR** form (situation, task, action, result), each tagged with what it proves (ownership, conflict, failure, influence, delivery under pressure). Most questions are answered by re-angling one of them. Keep each to about two minutes, with "I" for your actions and a number in the result.

| Question                                                                | What a strong answer contains                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
|-------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Tell me about yourself.                                                 | Ninety seconds: present role → the [thread](glossary.md#g-threads "Ways to run work at the same time. Threads share memory inside one program; processes are separate programs. In Python, the GIL (global interpreter lock) means only one thread runs Python code at once, so heavy calculation needs separate processes, while waiting on networks suits threads or async. An event loop is the scheduler behind async.") of past roles that leads here → why this role is the next step. End on what you want to build. |
| Describe your internships and previous project experience. (Bain R1 Q4) | Two or three experiences, each in one line of context + one decision you owned + one result. Point to the one you'd like to deep-dive and set up that conversation.                                                                                                                                                                                                                                                                                                                                                         |
| What's your proudest project?                                           | The iceberg above: a hard problem, a decision with a trade-off, the thing that broke, a measured result.                                                                                                                                                                                                                                                                                                                                                                                                                    |
| Why do you want to work here?                                           | Their specific problem (read the job description: Stripe's adversarial fraud, Apple's on-device scale), how your experience maps to it, and what you want to learn.                                                                                                                                                                                                                                                                                                                                                         |
| How do you manage projects under pressure?                              | Scope cuts made explicit, risks surfaced early, a simple version shipped first, stakeholders updated before they ask.                                                                                                                                                                                                                                                                                                                                                                                                       |
| Explaining technical challenges to non-technical stakeholders?          | Lead with the decision and its business impact, use one analogy (this course's muses are practice), show the trade-off as options with costs, never hide uncertainty.                                                                                                                                                                                                                                                                                                                                                       |
| A conflict with a team member.                                          | Disagree on substance not people, seek the data that would settle it, commit once decided, and say what you learned about the other view.                                                                                                                                                                                                                                                                                                                                                                                   |
| A time you made a mistake.                                              | A real one, owned without excuses, the fix, and the change you made so it can't recur (the range test in Chapter 27 is a model answer).                                                                                                                                                                                                                                                                                                                                                                                     |
| How do you stay up to date in ML?                                       | A deliberate, small system: a few sources, release notes of the tools you use, and reproducing one idea a month on real data.                                                                                                                                                                                                                                                                                                                                                                                               |

### 🎤 Say it in the room

> "The problem: the risk desk could hedge or cut 200 positions a month, about 1.5% of earnings events produced a violent gap against us, and the choice of what to hedge was mostly gut feel. I framed it as ranking, with success measured as precision at 200. Data: a million historical earnings events as versioned, point-in-time snapshots, a universe that included delisted companies, and a time-based split with an embargo so we never trained on the future. I started with logistic [regression](glossary.md#g-classreg "Classification predicts a category (yes or no, fraud or not). Regression predicts a number (how much, how many)."), then a random forest, then LightGBM. LightGBM won in a paired, repeated [cross-validation](glossary.md#g-crossval "Testing a model several times on different slices of the data and averaging, so one lucky or unlucky slice doesn't decide the result.") with a [corrected t-test](glossary.md#g-mcnemar "Statistical tests for comparing two models fairly. McNemar's test looks only at cases where the models disagree. The corrected t-test handles repeated tests on overlapping data. The bootstrap resamples the data many times to show how much a result could vary."). Loss was weighted binary cross-entropy for the imbalance, with early stopping on validation PR-AUC. We evaluated on a later earnings season, chose the threshold at risk-desk capacity, then shadow-ran it for a quarter before going live. It ships as a FastAPI service in Docker with drift monitoring, which paid off when a data vendor started sending [implied volatility](glossary.md#g-impliedvol "Implied volatility is how much the options market expects a stock to move, as a percentage. A basis point is one hundredth of a percent (so 25% is 2,500 basis points).") in basis points instead of percent. We caught it by exchange, fixed the pipeline and added a range test. If I did it again, I'd build the golden evaluation sets on day one."

---
[← Chapter 33](33-breadth.md) · [Contents](../README.md#chapters)
