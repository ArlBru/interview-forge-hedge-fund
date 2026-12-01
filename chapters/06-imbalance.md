[← Chapter 5](05-trees.md) · [Contents](../README.md#chapters) · [Chapter 7 →](07-experiments.md)

# Chapter 6 · 98.5% accurate, and it caught nobody

*Asked in: AI Eng · Round 1 · Q5 · Wipro · Round 1 · Q6 · Accenture AI/ML · R2 · Q5 · Apple · R1 · Q2 · Core-18 · Q8*

> How would you evaluate an ML model with an [imbalanced](glossary.md#g-imbalance "When one outcome is far rarer than the other, which is true of fraud, failures and market shocks.") [dataset](glossary.md#g-dataset "A dataset is a table of past records the computer learns from. A snapshot is a copy of that table frozen at one moment, saved with its date, so it can never change afterwards.")? Explain [precision](glossary.md#g-precrec "Precision: of the cases we flagged, how many were real. Recall: of all the real cases, how many we flagged."), recall, F1-score, and [PR-AUC](glossary.md#g-auc "Single-number summaries of how well a model ranks cases, across every possible cut-off. ROC-AUC: the chance a random real case scores above a random non-case. PR-AUC: summarises precision and recall together and is more informative when the cases are rare.").

> How do you evaluate an ML model? Precision, recall, [F1](glossary.md#g-f1 "A confusion matrix counts the four outcomes: correctly flagged, wrongly flagged (false positives), wrongly missed (false negatives), correctly left alone. F1 combines precision and recall into one number."), ROC-AUC.

> Which evaluation metrics would you use for an ML model?

> How do you handle class imbalance, and when would you prioritize precision over recall?

> When would you use precision, recall, F1-score or ROC-AUC?

> **📁 The case file · Chapter 6** · fund stage: **Signal & risk**
>
> **The business problem:** Only about 1 results announcement in 70 causes an overnight fall of 15% or more, so a model that never warns looks 98.5% "[accurate](glossary.md#g-accuracy "Accuracy is the share of all predictions that were right. When the event is rare, a model that always says 'no' scores very high accuracy and is useless.")" and is useless.
>
> **What this chapter builds:** Measures that match how the risk desk works: of the holdings we flag, how many really fall sharply; of all the sharp falls, how many we caught; and how well the 200 positions a month the desk can protect or reduce are chosen.
>
> **Goes in → comes out:** Model scores → a [cut-off](glossary.md#g-score "Most models output a score between 0 and 1, roughly the chance of the event. A threshold is the cut-off above which we act on it.") point that fits the desk's capacity
>
> **Why it matters to Optional Stopping:** The desk's protection budget goes to the positions most likely to fall, not to false alarms.
>
> **Next:** Chapter 7: proving a new model or strategy is better before switching.
>
> **My update for the tech lead, in plain language:** *Because only about 1 results announcement in 70 matters, 'accuracy' is meaningless here, so I've stopped reporting it. I now report how many of the 200 positions a month we flag turn out to be real, and how many real cases we miss. I set the cut-off to fit the risk desk's capacity; if their capacity changes, the cut-off should change with it.*

New words in this chapter, explained in the glossary:[Class imbalance (rare events)](glossary.md#g-imbalance)[Dataset and snapshot](glossary.md#g-dataset)[Precision and recall](glossary.md#g-precrec)[ROC-AUC and PR-AUC](glossary.md#g-auc)[F1 score and confusion matrix](glossary.md#g-f1)[Accuracy, and why it misleads on rare events](glossary.md#g-accuracy)[Probability score and threshold (cut-off)](glossary.md#g-score)[Reinforcement learning, reward and policy](glossary.md#g-rl)[Attention heads, layers and parameters](glossary.md#g-multihead)[Results announcement, 10-K and broker research](glossary.md#g-earnings)[Classification and regression](glossary.md#g-classreg)[Calibration](glossary.md#g-calibration)[Brier score and reliability diagram](glossary.md#g-brier)[Gaussian, Poisson and Bernoulli distributions](glossary.md#g-distributions)[Statistical (classical) models: regression, GLMs, PCA](glossary.md#g-classical)[Ranking metrics: recall@k, NDCG, CTR](glossary.md#g-ndcg)[Faithfulness and LLM-as-judge](glossary.md#g-faithful)[Large language model (LLM)](glossary.md#g-llm)[Long/short, multi-strategy and portfolio manager (PM)](glossary.md#g-msci)[Oversampling (SMOTE), class weights and focal loss](glossary.md#g-smote)[Training, validation and test data](glossary.md#g-split)[Data leakage](glossary.md#g-leakage)[Label (outcome)](glossary.md#g-label)[Drift](glossary.md#g-drift)[Stratified sampling and splits](glossary.md#g-stratified)[Cross-validation](glossary.md#g-crossval)

The first dashboard proudly said 98.5% accuracy. The model predicted "no gap" for every position. With 1.5% positives, doing nothing scores 98.5%. Accuracy [rewards](glossary.md#g-rl "Learning to make a sequence of decisions by trying actions and seeing their results. The reward is the score for each outcome; the policy is the learned rule for what to do in each situation.") you for agreeing with the majority, and on rare events the majority is the uninteresting class.

![The black swan of 1697](../art/imbalance.svg)

> **The muse: The black swan of 1697.** For Roman writers a black swan was the proverbial impossible thing: Juvenal called a perfect wife "a rare bird, very like a black swan". Europeans were sure every swan was white, because every swan they had ever counted was. Then in 1697 the Dutch explorer Willem de Vlamingh sailed up a river in Western Australia and found them, black. Centuries of observation were overturned by one sighting.
>
> **The bridge.** Gap risk lives here. Count earnings events and almost all are white swans: the stock moves a little and life goes on. A model that always says "white" is 98.5% accurate and useless, because the whole point of a risk desk is the one bird in seventy that isn't. So accuracy goes in the bin, and we measure what the desk lives by: of the 200 positions we flag, how many really gapped, and how many of the gaps we caught.

![Sketch after The Census at Bethlehem](../art/paintings/imbalance.svg)

> **The painting (add-on): *The Census at Bethlehem***, Pieter Bruegel the Elder, 1566, Royal Museums of Fine Arts, Brussels.
>
> Bruegel moved the Nativity census to a Flemish village in winter. Tax collectors take payments at an inn, children skate, a pig is slaughtered, people trudge through the snow. Somewhere in the crowd, easy to miss, a woman on a donkey is led by a man with a carpenter's saw: Mary and Joseph, the reason the painting exists, as small as everyone else.
>
> **In the picture.** That's what a rare-event dataset looks like. Ninety-nine figures are ordinary days and one is the story. A model that says "nobody important here" is 98.5% accurate and has missed the point. So we judge the gap-risk model by whether it can circle the right figure: precision and recall, and precision among the 200 positions the risk desk can actually act on.

### The maths

> **💡 In plain words**
>
> Every flagged-or-not decision lands in one of four boxes: correctly flagged (TP), flagged but fine (FP), missed (FN), correctly left alone (TN).
>
> **Precision** = of everything we flagged, the share that was real. **Recall** = of everything real, the share we flagged. **F₁** combines the two, and drops sharply if either is poor. **PR-AUC** summarises precision and recall across every possible cut-off in one number; a model that guesses at random scores the base rate (here about 1.5%), not 50%.
>
> **ROC-AUC** is the chance that a randomly chosen real case scores higher than a randomly chosen normal one: 0.5 is a coin toss, 1 is perfect. The final point is why rare events need care: ROC-AUC counts the huge pile of correctly-ignored cases, which makes it look flattering; precision-based measures don't, so they're more honest when real cases are rare.

    Precision = TP / (TP + FP)   Recall = TP / (TP + FN)

*Precision: of the positions we flagged, how many were real? Recall: of the real ones, how many did we catch?*

    F₁ = 2PR / (P + R) = 2TP / (2TP + FP + FN)

*A harmonic mean: it collapses if either side does. F_β [weights](glossary.md#g-multihead "A model's parameters (or weights) are the millions or billions of numbers it adjusts while learning. They're organised in layers stacked on top of each other; within each attention layer, several 'heads' each look for a different kind of relationship between words.") recall β times as much as precision.*

    PR-AUC ≈ AP = Σₙ (Rₙ − Rₙ₋₁) · Pₙ

*The area under the precision–recall curve across all thresholds. A random model scores the prevalence, not 0.5.*

    TPR = TP / (TP + FN)   FPR = FP / (FP + TN)   ROC-AUC = P(s(pos) > s(neg))

*The ROC curve plots TPR against FPR over all thresholds. Its area is the probability that a random positive outranks a random negative: 0.5 is a coin, 1 is perfect.*

Note what F1 ignores: true negatives. That's exactly why it suits rare events. ROC-AUC uses the false-positive rate, FP / (FP + TN), and with a huge TN count, thousands of false alarms barely move it. That's why ROC-AUC can look rosy while precision is dreadful. In the figure below, move the prevalence: ROC-AUC doesn't budge, while PR-AUC collapses with the base rate. ROC-AUC measures ranking. PR-AUC measures how useful the top of the list is when positives are rare.

> 🎛️ **Interactive figure:** Move the prevalence and the threshold. Watch accuracy lie and PR-AUC tell the truth.. Open it on the [course site](https://arlbru.github.io/interview-forge-hedge-fund/#imbalance).

### Metrics by task

> **💡 In plain words**
>
> A reference table: what to measure for each kind of task. In plain terms:
>
> **[Classification](glossary.md#g-classreg "Classification predicts a category (yes or no, fraud or not). Regression predicts a number (how much, how many).")** (yes/no or categories): precision, recall and their combinations; whether probabilities can be trusted ([calibration](glossary.md#g-calibration "Whether a model's probabilities can be taken literally: of all the cases it calls 20% likely, do about 20% happen?")). **Regression** (predicting an amount): MAE is the average size of the miss, in money; RMSE punishes big misses more; R² is the share of variation explained. **Ranking and search**: is the right item near the top? **Text generation**: does the answer stick to its sources, and is it relevant?
>
> The last row matters most: **always** pair technical measures with a business measure (money saved, how often a flagged case was worth reviewing) and check results separately for each segment, because a good average can hide a group where the model fails.

| Task                  | Metrics                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
|-----------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Classification        | Precision, recall, F1/F_β, PR-AUC, ROC-AUC, log loss, calibration ([Brier](glossary.md#g-brier "Ways to check whether probabilities are honest. The Brier score is the average squared gap between predicted probability and what happened. A reliability diagram plots predicted against actual rates.") score, reliability curves), confusion matrix; macro versus micro averages for multi-class                                                                                                                          |
| Regression            | MAE (robust, in pounds), RMSE = √(mean (y − ŷ)²) (punishes big misses), MAPE (unstable near zero), R², [Poisson](glossary.md#g-distributions "Standard shapes for randomness. Gaussian (normal): the bell curve, for measurements. Poisson: for counts of events. Bernoulli: for yes/no outcomes.") or Gamma deviance for [GLMs](glossary.md#g-classical "Long-established statistical methods: fitting lines and curves to data (regression and GLMs), and summarising many variables into a few main directions (PCA).")   |
| Ranking and retrieval | Precision@k, recall@k, MRR, [NDCG](glossary.md#g-ndcg "Ways to measure a ranked list. Recall@k: is the right item somewhere in the top k? NDCG: are the best items near the top, with more credit for higher places? CTR (click-through rate): how often people click what's shown.") (Chapters 15, 18 and 21)                                                                                                                                                                                                               |
| Generation            | [Faithfulness](glossary.md#g-faithful "Faithfulness measures whether an answer sticks to what its sources say. An LLM judge is a language model used to grade answers automatically, checked against human grading."), answer relevance, exact match or F1 for extraction, calibrated [LLM](glossary.md#g-llm "An AI model trained on enormous amounts of text to predict the next piece of text. That simple skill, at scale, lets it answer questions, summarise and write.") judges; BLEU and ROUGE only for narrow tasks |
| Always                | A business metric (losses prevented, review hit rate) and slices by segment                                                                                                                                                                                                                                                                                                                                                                                                                                                  |

### When precision beats recall, and vice versa

> **💡 In plain words**
>
> It depends on which mistake costs more.
>
> Favour **precision** (few false alarms) when acting on a false alarm is expensive or harmful: blocking a genuine customer, spending a limited team's time on non-problems, or taking an automatic action someone will have to undo.
>
> Favour **recall** (miss as little as possible) when missing a real case is disastrous and checking a false alarm is cheap: safety defects, sanctions screening, or anything where a person will review the flag anyway.
>
> The common answer is both, at different cut-offs: a low bar to *flag for a person to look at*, and a much higher bar to *act automatically*.

Prioritise **precision** when a false alarm is expensive or harmful: blocking a genuine customer's payment, buying hedges you didn't need when the risk desk's capacity is fixed, auto-cutting a position the [PM](glossary.md#g-msci "A long/short fund buys some stocks (long) and bets against others (short). A multi-strategy fund runs many independent teams (pods), each led by a portfolio manager (PM), sharing one risk desk.") believes in. Prioritise **recall** when a miss is catastrophic and alarms are cheap to check: sanctions screening, safety defects, flagging positions for a human risk review. Often you use both: high recall to flag for review, high precision to act automatically.

### The code

```python
# Chapter 5: evaluating with 1% positives
import numpy as np
from sklearn.datasets import make_classification
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (accuracy_score, average_precision_score, f1_score,
                             precision_recall_curve, precision_score, recall_score,
                             roc_auc_score)
from sklearn.model_selection import train_test_split

X, y = make_classification(n_samples=50_000, n_features=20, weights=[0.99],
                           class_sep=0.8, random_state=1)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, stratify=y, random_state=1)

print(f"'always legit' accuracy: {accuracy_score(y_te, np.zeros_like(y_te)):.3f}  <- the trap")

clf = LogisticRegression(class_weight="balanced", max_iter=1000).fit(X_tr, y_tr)
scores = clf.predict_proba(X_te)[:, 1]
pred = scores >= 0.5
print(f"precision {precision_score(y_te, pred):.3f}  recall {recall_score(y_te, pred):.3f}"
      f"  F1 {f1_score(y_te, pred):.3f}")
print(f"ROC-AUC {roc_auc_score(y_te, scores):.3f}   PR-AUC {average_precision_score(y_te, scores):.3f}"
      f"   PR-AUC of a coin {y_te.mean():.3f}")

# Pick the threshold the business can afford: best recall with precision >= 0.30
prec, rec, thr = precision_recall_curve(y_te, scores)
ok = np.where(prec[:-1] >= 0.30)[0]
best = ok[np.argmax(rec[ok])]
print(f"threshold {thr[best]:.3f} -> precision {prec[best]:.3f}, recall {rec[best]:.3f}")
```

📄 [`code/06-imbalance/c05_imbalance.py`](../code/06-imbalance/c05_imbalance.py). Output when run:

    'always legit' accuracy: 0.985  <- the trap
    precision 0.036  recall 0.670  F1 0.069
    ROC-AUC 0.766   PR-AUC 0.155   PR-AUC of a coin 0.015
    threshold 0.861 -> precision 0.300, recall 0.130

Notice that [class_weight](glossary.md#g-smote "Ways to stop a model ignoring rare cases: create extra synthetic rare examples (SMOTE), give rare cases more weight in training (class weights), or focus training on the hard cases (focal loss).")="balanced" moves the scores, so the default 0.5 threshold flags far too many positions. Always choose the threshold on [validation](glossary.md#g-split "Past data is divided into three parts: one to learn from (training), one to tune settings on (validation), and one kept locked away to give an honest final score (test).") data, against what the business can afford to review.

### ⚖️ The trade-off card

**Why this**

Choose the cut-off for flagging based on what mistakes cost and on the risk desk's capacity of 200 positions a month. The number leadership cares about is how many of those flagged turn out to be real.

**Where it breaks**

- Measures that depend on how rare the cases are can't be compared across datasets with different rates.
- Creating extra artificial examples of rare cases before splitting the data [leaks](glossary.md#g-leakage "When information that won't be available at prediction time sneaks into training, so the model looks far better in testing than it will in real life.") information into the test.
- Re-balancing the data makes the model's probabilities less realistic.

**How you'd know it's getting worse**

- Track weekly how many of the flagged cases turn out to be real.
- Track whether the cases are getting rarer or more common.
- Track how many cases are flagged, and whether the model's probabilities still match reality.

#### ⚙️ The technical version, for the interview

**Why this**

PR-AUC to compare models, and precision and recall at a chosen threshold to operate one. The threshold comes from costs or review capacity. The risk desk can hedge or cut 200 positions a month, so precision@200 is the number the CRO cares about.

**Where it breaks**

- PR-AUC depends on prevalence, so you can't compare it across datasets with different base rates.
- Oversampling (SMOTE) before splitting leaks data.
- Resampling distorts calibrated probabilities.

**How you'd know it's getting worse**

- Track precision@k weekly on newly [labelled](glossary.md#g-label "The answer we want the model to predict, recorded for past cases: what actually happened.") cases.
- Track prevalence [drift](glossary.md#g-drift "When the data coming into a live model gradually (or suddenly) differs from the data it was trained on, so its predictions become less reliable.").
- Track the share of flags above threshold, and calibration on a reliability diagram.

### 🎤 Say it in the room

> "With imbalance, accuracy is meaningless. Predicting the majority class gets 98.5% here. Before any metric, I start from the decision the model supports and what each kind of error costs. Precision is the share of flagged cases that are real. Recall is the share of real cases we catch. F1 is their harmonic mean, so it ignores true negatives, which is what you want for rare events. To compare models I use PR-AUC, or average precision, whose random baseline is the prevalence, rather than ROC-AUC. ROC-AUC is the probability that a random positive outranks a random negative. It's a fine ranking measure for balanced data, but the huge number of negatives flatters it. Then I pick an operating threshold on validation data from the business cost or capacity, say precision at 200 reviews a month. I keep splits [stratified](glossary.md#g-stratified "Sampling or splitting so each group keeps the same proportion as in the whole dataset, which matters for rare cases."), apply any resampling to training data only, and check calibration."

### Follow-ups they'll ask

How do you choose the threshold from costs?  
With calibrated probability p, flag when p · C_(FN) \> (1 − p) · C_(FP), so the threshold is C_(FP) / (C_(FP) + C_(FN)).

SMOTE or class weights?  
Class weights first: simple, no synthetic points. SMOTE can help some models but can invent unrealistic examples, and it must happen inside the training [fold](glossary.md#g-crossval "Testing a model several times on different slices of the data and averaging, so one lucky or unlucky slice doesn't decide the result.") only.

When is ROC-AUC still useful?  
When classes are more balanced, or when you care about ranking quality across the whole population rather than the top of the list.

---
[← Chapter 5](05-trees.md) · [Contents](../README.md#chapters) · [Chapter 7 →](07-experiments.md)
