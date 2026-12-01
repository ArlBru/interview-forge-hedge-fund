[← Chapter 6](06-imbalance.md) · [Contents](../README.md#chapters) · [Chapter 8 →](08-fraud.md)

# Chapter 7 · Is the new model better, or just luckier?

*Asked in: AI Eng · Round 1 · Q7*

> How would you design an ML experiment to compare two different models? Explain hypothesis, metrics, [validation](glossary.md#g-split "Past data is divided into three parts: one to learn from (training), one to tune settings on (validation), and one kept locked away to give an honest final score (test)."), and statistical [significance](glossary.md#g-significance "A way to judge whether a difference is real or could easily be chance. The p-value is the probability of seeing a difference this large if there were really no difference.").

> **📁 The case file · Chapter 7** · fund stage: **Signal & risk**
>
> **The business problem:** A new model beat the old one by a small margin in one test, and a portfolio manager's new strategy shows excellent past results. The chief risk officer asks whether either is real or luck.
>
> **What this chapter builds:** A fair testing procedure: both models are tested on exactly the same data; the result is checked with a statistical test that measures how likely it is to be chance; the past performance of a strategy is discounted for how many versions were tried before this one; and the new approach runs on paper before real money is used.
>
> **Goes in → comes out:** Two candidate models or strategies → an evidence-based decision on which one to use
>
> **Why it matters to Optional Stopping:** Capital and trust go to ideas that are proven, not to ones that looked good by chance.
>
> **Next:** Chapter 8: people trying to manipulate the market.
>
> **My update for the tech lead, in plain language:** *The new model's lead over the old one was small, so I ran a fair, repeated test on identical data before recommending it. I'll only recommend switching when the gain is bigger than what chance alone would produce, and after a trial running alongside the old model. That costs a few weeks, but it avoids switching on a fluke.*

New words in this chapter, explained in the glossary:[Training, validation and test data](glossary.md#g-split)[Statistical significance and p-value](glossary.md#g-significance)[Decision trees, random forests and gradient boosting](glossary.md#g-trees)[Classification and regression](glossary.md#g-classreg)[Sharpe ratio](glossary.md#g-sharpe)[Cross-validation](glossary.md#g-crossval)[Back-test](glossary.md#g-backtest)[Precision and recall](glossary.md#g-precrec)[Guardrails](glossary.md#g-guardrails)[Latency](glossary.md#g-latency)[Calibration](glossary.md#g-calibration)[A/B test and shadow mode](glossary.md#g-abtest)[Bias and variance](glossary.md#g-biasvar)[Drift](glossary.md#g-drift)[Data leakage](glossary.md#g-leakage)[Overfitting (memorising)](glossary.md#g-overfitting)

[LightGBM](glossary.md#g-trees "A decision tree is a flowchart of yes/no questions learned from data. A random forest averages hundreds of trees built slightly differently. Gradient boosting builds trees one after another, each correcting the previous ones' mistakes.") beat logistic [regression](glossary.md#g-classreg "Classification predicts a category (yes or no, fraud or not). Regression predicts a number (how much, how many).") by 0.004 PR-AUC on one split. The CRO asked the only question that matters: "Is that real?" In 1935 Ronald Fisher designed an experiment to test a lady who said she could tell whether milk was poured into the cup before the tea. The logic hasn't changed: decide the test before you look, and ask how surprising the result would be if nothing were going on.

![Borges' Garden of Forking Paths](../art/experiments.svg)

> **The muse: Borges' Garden of Forking Paths.** In Jorge Luis Borges' 1941 story, a Chinese scholar's labyrinth turns out to be a novel in which every choice is taken at once. Each fork spawns every possible future, and they all branch again. The statistician Andrew Gelman borrowed the title for a quieter danger: an analyst who tries many reasonable paths through the data and reports the one that worked, without ever meaning to cheat.
>
> **The bridge.** Quant research is a garden of forking paths. Try 32 lookback windows, 10 universes and 5 rebalancing rules, and something will show a Sharpe ratio of 2 by luck. So decide the test before you look, compare models on identical folds with a corrected test, correct for every path you walked, and deflate the Sharpe for the number of trials. The only honest backtest is one that remembers its siblings.

![Sketch after An Experiment on a Bird in the Air Pump](../art/paintings/experiments.svg)

> **The painting (add-on): *An Experiment on a Bird in the Air Pump***, Joseph Wright of Derby, 1768, National Gallery, London.
>
> By candlelight, a travelling lecturer pumps the air out of a glass bowl with a white cockatoo inside. His hand is on the valve: he can let the air back in or not. Around the table the audience reacts. Two men time it calmly, a girl hides her eyes, a young couple only have eyes for each other.
>
> **In the picture.** Wright painted the moment science becomes an experiment: a controlled intervention and an outcome you watch for. I've added the control bowl the lecturer forgot. Comparing two models, or a strategy against its backtest, needs the same discipline: the same folds for both, a test chosen in advance, a corrected p-value, and a deflated Sharpe if you've tried many birds.

### The design, in order

- **Hypothesis, written first.** H₀: the mean difference in PR-AUC between B and A is 0. H₁: B is better. State the minimum gain worth shipping (practical significance).
- **Metrics.** One primary metric (PR-AUC, or [precision@200](glossary.md#g-precrec "Precision: of the cases we flagged, how many were real. Recall: of all the real cases, how many we flagged.")), plus [guardrails](glossary.md#g-guardrails "Checks and limits placed around an AI system: what goes in, what comes out, and what actions it may take."): [latency](glossary.md#g-latency "How long one request takes, from asking to getting the answer."), [calibration](glossary.md#g-calibration "Whether a model's probabilities can be taken literally: of all the cases it calls 20% likely, do about 20% happen?"), fairness across segments.
- **Validation.** Both models on *identical* splits (paired), with repeated stratified k-fold, or rolling time-based folds if time matters. The same preprocessing inside each fold. A final held-out test used once.
- **Significance.** A paired test on the per-fold differences, with a confidence interval, not just a p-value.
- **Multiple comparisons.** Compared ten variants? Correct for it (Holm or Bonferroni), or you'll "discover" noise.
- **Online.** Finally an [A/B](glossary.md#g-abtest "An A/B test runs the old and new versions side by side on real traffic and compares outcomes. Shadow mode runs the new version silently alongside the old one, without acting on its answers.") test with a fixed sample size from a power calculation, the right randomisation unit, a sample-ratio-mismatch check, and no peeking.

### The maths

Cross-validation folds share training data, so the per-fold differences aren't independent and a naive t-test is overconfident. Nadeau and Bengio (2003) inflate the [variance](glossary.md#g-biasvar "Two opposite ways a model can be wrong. High bias: too simple, missing real patterns. High variance: too sensitive, chasing noise. Good models balance the two.") to correct for this:

    t = d̄ / √( (1/k + n_test/n_train) · s_d² )   with k − 1 degrees of freedom

With a single shared test set, **McNemar's test (1947)** looks only at the disagreements: b cases A got right and B got wrong, and c cases the other way round.

    χ² = (|b − c| − 1)² / (b + c)   with 1 degree of freedom

> 🎛️ **Interactive figure:** McNemar's test: only the disagreements count. Open it on the [course site](https://arlbru.github.io/interview-forge-hedge-fund/#experiments).

### The code

```python
# Chapter 6: is model B really better than model A?
import numpy as np
from scipy import stats
from sklearn.datasets import make_classification
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score
from sklearn.model_selection import RepeatedStratifiedKFold

X, y = make_classification(n_samples=8_000, n_features=25, n_informative=8,
                           weights=[0.95], random_state=3)
A = lambda: LogisticRegression(max_iter=2000)
B = lambda: HistGradientBoostingClassifier(random_state=0)

# Paired: both models see exactly the same folds
cv = RepeatedStratifiedKFold(n_splits=5, n_repeats=5, random_state=0)
diffs = []
for tr, te in cv.split(X, y):
    a = average_precision_score(y[te], A().fit(X[tr], y[tr]).predict_proba(X[te])[:, 1])
    b = average_precision_score(y[te], B().fit(X[tr], y[tr]).predict_proba(X[te])[:, 1])
    diffs.append(b - a)
d = np.array(diffs); k = len(d)

# Nadeau-Bengio corrected t-test: folds overlap, so inflate the variance
n_te, n_tr = len(y) / 5, len(y) * 4 / 5
t = d.mean() / np.sqrt((1 / k + n_te / n_tr) * d.var(ddof=1))
p = 2 * stats.t.sf(abs(t), df=k - 1)
lo, hi = np.percentile(np.random.default_rng(0).choice(d, (10_000, k)).mean(1), [2.5, 97.5])
print(f"mean PR-AUC gain {d.mean():+.3f}   bootstrap 95% CI [{lo:+.3f}, {hi:+.3f}]")
print(f"corrected t = {t:.2f}, p = {p:.4f}")

# McNemar on one shared test set: only the disagreements matter
b_, c_ = 41, 19     # A right & B wrong, A wrong & B right
chi2 = (abs(b_ - c_) - 1) ** 2 / (b_ + c_)
print(f"McNemar chi2 = {chi2:.2f}, p = {stats.chi2.sf(chi2, df=1):.4f}")

# Strategies too: is a backtested Sharpe ratio real? SE(SR) ~ sqrt((1 + SR^2/2) / T)
T_days, sr_daily = 504, 1.8 / np.sqrt(252)                 # two years, annualised Sharpe 1.8
se = np.sqrt((1 + 0.5 * sr_daily ** 2) / T_days)
print(f"Sharpe 1.80 over 2y: 95% CI [{(sr_daily - 1.96 * se) * np.sqrt(252):.2f}, {(sr_daily + 1.96 * se) * np.sqrt(252):.2f}] annualised")
n_trials = 32                                                # the garden of forking paths
best_by_luck = stats.norm.ppf(1 - 1 / n_trials) * se * np.sqrt(252)
print(f"best of {n_trials} zero-skill backtests is expected near Sharpe {best_by_luck:.2f}: deflate before you believe")
```

📄 [`code/07-experiments/c06_compare.py`](../code/07-experiments/c06_compare.py). Output when run:

    mean PR-AUC gain +0.179   bootstrap 95% CI [+0.168, +0.190]
    corrected t = 11.66, p = 0.0000
    McNemar chi2 = 7.35, p = 0.0067
    Sharpe 1.80 over 2y: 95% CI [0.41, 3.19] annualised
    best of 32 zero-skill backtests is expected near Sharpe 1.32: deflate before you believe

### ⚖️ The trade-off card

**Why this**

Testing both models on exactly the same data removes luck from the comparison, and a proper statistical test shows whether the improvement is real and how large it is.

**Where it breaks**

- Checking the results again and again until they look good makes false wins likely.
- Gains in testing can shrink in real use because people react to the system.
- Shuffling data that has a time order makes results look better than they are.
- A statistically real gain can still be too small to matter to the business.

**How you'd know it's getting worse**

- The winner's lead shrinks when re-tested on fresh months.
- The real-world improvement is smaller than the tested improvement.
- The groups in a live trial end up different sizes, which suggests the trial is broken.

#### ⚙️ The technical version, for the interview

**Why this**

Paired designs remove the variance that comes from which split you happened to draw. A corrected test and a bootstrap interval show both whether the gain is real and how big it is.

**Where it breaks**

- Repeated peeking inflates false positives.
- Offline gains may not survive online, because of feedback loops and behaviour change.
- Shuffled CV on time-dependent data is optimistic.
- Statistical significance isn't business significance.

**How you'd know it's getting worse**

- The winner's margin shrinks when you re-test on fresh months.
- Online uplift is smaller than the offline gain.
- Sample-ratio mismatch in the A/B split.

### 🎤 Say it in the room

> "I write the hypothesis and the minimum worthwhile effect before running anything: H-zero, the two models have equal PR-AUC. I choose one primary metric tied to the business, plus guardrails like latency and calibration. Both models get identical folds, repeated stratified k-fold or time-based if there's [drift](glossary.md#g-drift "When the data coming into a live model gradually (or suddenly) differs from the data it was trained on, so its predictions become less reliable."), so the comparison is paired. Folds overlap, so I use the Nadeau–Bengio corrected t-test and report a bootstrap confidence interval. On a single test set, I'd use McNemar's test on the disagreements. If I tried many variants, I correct for multiple comparisons. For strategies, Sharpe ratios need the same care: the standard error of a Sharpe is roughly the square root of one plus half Sharpe-squared, over the number of periods, and after many backtests I'd deflate it. The final proof is an A/B test or a paper-trading period with a pre-computed sample size and no peeking."

### Follow-ups they'll ask

What's statistical power?  
The probability of detecting a real effect of a given size. It sets your sample size before you start, and stops you running underpowered tests that "find nothing".

p = 0.03. Ship it?  
Only if the effect size is worth its cost and complexity, the guardrails hold, and it wasn't one of twenty tries.

Why not compare on the test set many times?  
Every look [leaks](glossary.md#g-leakage "When information that won't be available at prediction time sneaks into training, so the model looks far better in testing than it will in real life.") information. You end up [overfitting](glossary.md#g-overfitting "When a model learns the quirks of its training data so closely that it fails on new data. It has memorised rather than learned.") to the test set. Keep it sealed for the final decision.

---
[← Chapter 6](06-imbalance.md) · [Contents](../README.md#chapters) · [Chapter 8 →](08-fraud.md)
