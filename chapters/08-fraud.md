[← Chapter 7](07-experiments.md) · [Contents](../README.md#chapters) · [Chapter 9 →](09-transformers.md)

# Chapter 8 · Abuse that fights back: market surveillance, adversaries, late labels and graphs

*Asked in: Stripe MLE role · implied · Bain · Round 4 · AIMLInterviews · system design*

> Questions the Stripe Transaction Risk role implies: How do you build fraud models when labels are noisy, delayed and adversarial? How do you evaluate a model whose own decisions hide the labels? Where do graph signals, transformers over payment sequences and LLMs fit?

> Bain, Round 4: design an end-to-end solution for a real-world business scenario. Explain the architecture, components and data flow, and justify the design.

> **📁 The case file · Chapter 8** · fund stage: **Signal & risk**
>
> **The business problem:** The regulator asked why the fund's monitoring missed a market manipulation pattern for three months. The traders involved had learned what the fixed alert rules looked for and worked around them.
>
> **What this chapter builds:** Ways to keep up: only treat a case as confirmed abuse once compliance has concluded; keep a random sample of activity reviewed regardless of score so the system's real performance stays measurable; look at orders that were placed and cancelled, not just trades that happened; and link accounts that share owners, devices or timing.
>
> **Goes in → comes out:** Orders, trades and the links between accounts → monitoring that keeps pace with manipulation
>
> **Why it matters to Optional Stopping:** Missed market abuse leads to regulatory fines and reputational damage.
>
> **Next:** Part II, Chapter 9: reading the documents.
>
> **My update for the tech lead, in plain language:** *Our rule-based alerts missed a manipulation pattern because the traders learned the rules. I've added a model that also looks at cancelled orders and links between accounts, a random sample of activity reviewed whatever the score so we can measure honestly, and we only learn from cases once compliance has concluded. The random reviews cost compliance time, which I'd like you to approve.*

The regulator's letter was polite. Optional Stopping's surveillance system had missed a layering pattern for three months: large orders placed and cancelled to move the price, then a fill on the other side. The rules-based alerts hadn't broken. The abusers had read them and adapted: smaller orders, more accounts, timing spread across venues. Most ML assumes the world ignores your model. Market abuse, like payment fraud, is the case where the world studies it. Lewis Carroll's Red Queen put it best: here, you must run as fast as you can just to stay in the same place.

![Silver Blaze and the dog that didn't bark](../art/fraud.svg)

> **The muse: Silver Blaze and the dog that didn't bark.** In Conan Doyle's 1892 story "Silver Blaze", a racehorse vanishes from its stable in the night. An inspector asks Sherlock Holmes whether anything else deserves his attention. "To the curious incident of the dog in the night-time." "The dog did nothing in the night-time." "That was the curious incident." The dog hadn't barked, so the intruder was someone it knew.
>
> **The bridge.** Market abuse often hides in the silence. A spoofer's large orders are placed and cancelled, so they never trade, and a fills-only model never sees them. An insider looks like any familiar account until you notice the trade came just before the announcement. So surveillance models the orders that didn't execute, the links between accounts that look independent, and the labels we never get to see because we blocked the trade.

![Sketch after The Cheat with the Ace of Diamonds](../art/paintings/fraud.svg)

> **The painting (add-on): *The Cheat with the Ace of Diamonds***, Georges de La Tour, c. 1636–38, Louvre, Paris.
>
> La Tour's card table is a silent conspiracy. A rich young man studies his cards. A courtesan glances sideways at her maid, the maid glances at the cheat, and the cheat, looking straight at us, slides an ace of diamonds from behind his back. No one says anything. Everything is in the glances.
>
> **In the picture.** Market abuse hides the same way. One account looks innocent; the conspiracy is in the links between accounts, the orders placed and cancelled, the timing that lines up a little too well. I've drawn the glances as a graph, because that's how surveillance finds rings: shared owners, devices and timing, connected components, and the hidden card that never shows up in the fills.

### A design formula for any business scenario

The AIMLInterviews guide recommends a nine-step formula for ML system design. It's a strong spine for Bain's Round 4, and here it is applied to fraud and market abuse:

| Step                                | Applied to fraud and market abuse                                                                                                                                                                                                                                |
|-------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1\. Problem formulation             | Score each event (signup, payment, order, trade) for abuse; decide allow, block or escalate. For a fund: spoofing, wash trades, front-running and trading ahead of news. The business goal is losses and regulatory fines prevented minus good activity blocked. |
| 2\. Metrics                         | Offline: PR-AUC, recall at a fixed false-positive rate. Online: fraud loss rate, block rate, false-decline rate, review hit rate.                                                                                                                                |
| 3\. Architecture (MVP)              | Rules + one model + a review queue, then grow                                                                                                                                                                                                                    |
| 4\. Data                            | Events, chargebacks and disputes (labels, delayed), analyst decisions (noisy), network-wide signals                                                                                                                                                              |
| 5\. Features                        | Velocity counts over windows, device and IP fingerprints, graph features, sequence embeddings, merchant context                                                                                                                                                  |
| 6\. Model and offline evaluation    | GBDT baseline; transformers over event sequences; graph models; time-split evaluation with matured labels only                                                                                                                                                   |
| 7\. Prediction service              | Real-time scoring in tens of milliseconds, an online feature store, rules as a safety net                                                                                                                                                                        |
| 8\. Online testing and deployment   | Shadow, then canary, with a random holdout to keep unbiased labels                                                                                                                                                                                               |
| 9\. Scaling, monitoring and updates | Drift and attack detection, frequent retraining, per-customer thresholds and models                                                                                                                                                                              |

### What makes fraud different

- **Delayed labels.** Chargebacks arrive weeks later, so last week looks falsely clean. Train and evaluate only on matured windows, and model the maturity curve.
- **Noisy labels.** "Friendly fraud", disputes lost for paperwork reasons, compliance analysts disagreeing about intent. Use robust losses, label-quality weights, and audits.
- **Selective labels.** You never learn whether a *blocked* payment or order was abusive. Keep a small random exploration holdout and correct with inverse propensity weights, or the model trains only on what it already let through.
- **Adversarial drift.** Attackers probe and adapt, so concept drift is constant. Retrain often, favour signals that are expensive to fake (network-level behaviour), and red-team your own model.
- **Graph intelligence.** Fraud and abuse rings reuse cards, devices, IPs, addresses and linked trading accounts. Connected components, shared-entity counts and graph neural networks expose them where single-account features can't.
- **Sequences.** A transformer over a customer's event history (signup → trial → small test payments → big purchase) learns patterns no hand-written velocity feature captures.
- **LLMs and agents** help analysts summarise cases, explain decisions, and investigate emerging threats. Keep them out of the millisecond decision path.
- **Customisation.** Large customers have different risk appetites. Expose per-customer thresholds, rules and fine-tuned heads on a shared backbone.

&nbsp;

    P(Y = 1 | X) observed only where decision = allow  ⇒  estimate with weights 1 / P(allow | x)

*Inverse propensity scoring: a 2% random holdout of would-be-blocked events, each weighted by 50, repairs the blind spot.*

### The code

```python
# Fraud that fights back: graph signals, label delay, and evaluating a model that hides its own labels
import numpy as np
rng = np.random.default_rng(31)

# 1. GRAPH: accounts linked by shared cards/devices/IPs. Fraud rings share infrastructure.
def components(n, edges):
    parent = list(range(n))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]       # path halving
        return x
    for a, b in edges:
        parent[find(a)] = find(b)                              # union
    return np.array([find(i) for i in range(n)])

n = 10_000
edges = [(rng.integers(n), rng.integers(n)) for _ in range(3_000)]          # ordinary sharing
ring = rng.choice(n, 40, replace=False)
edges += [(ring[i], ring[(i + 1) % 40]) for i in range(40)]                 # a ring chained through shared devices
comp = components(n, edges)
size = np.bincount(comp)[comp]                                              # feature: cluster size
print(f"ring members' cluster size {np.median(size[ring]):.0f} vs typical {np.median(size):.0f}")

# 2. LABEL DELAY: chargebacks arrive weeks later. Recent data looks falsely clean.
true_rate = 0.01
days_since = np.arange(0, 120)
matured = 1 - np.exp(-days_since / 30)                                      # share of fraud reported by now
for d in (7, 30, 90):
    print(f"day {d:>2}: observed fraud rate {true_rate * matured[d]:.3%} (true {true_rate:.1%})")

# 3. SELECTIVE LABELS: blocked payments never get a label. Keep a small random holdout.
N = 200_000
score = rng.beta(1, 30, N)
fraud = rng.random(N) < score * 2                                           # truth (unknown in practice)
block = score > 0.12
explore = rng.random(N) < 0.02                                              # 2%: let through regardless
labelled = ~block | explore
w = np.where(block & explore, 1 / 0.02, 1.0)                               # inverse propensity weight
naive = fraud[labelled & ~block].mean()
ipw = np.sum(w[labelled] * fraud[labelled]) / np.sum(w[labelled])
print(f"fraud rate: naive on allowed {naive:.3%} | IPS-corrected {ipw:.3%} | truth {fraud.mean():.3%}")
```

📄 [`code/08-fraud/c31_fraud.py`](../code/08-fraud/c31_fraud.py). Output when run:

    ring members' cluster size 126 vs typical 1
    day  7: observed fraud rate 0.208% (true 1.0%)
    day 30: observed fraud rate 0.632% (true 1.0%)
    day 90: observed fraud rate 0.950% (true 1.0%)
    fraud rate: naive on allowed 5.941% | IPS-corrected 6.682% | truth 6.492%

### ⚖️ The trade-off card

**Why this**

Looking across all accounts spots manipulation before any single account looks odd, and links between accounts and cancelled-order patterns are hard to fake. Reviewing a random sample of activity is the price of measuring honestly.

**Where it breaks**

- The random sample lets some abuse go unflagged at first, so budget for it.
- Links between accounts must only use information known at the time.
- Very detailed models can be too slow for real-time monitoring.

**How you'd know it's getting worse**

- Weekly: of the cases flagged, how many compliance confirmed.
- Complaints about legitimate trading being held up.
- New clusters of linked accounts, or many scores sitting just under the cut-off, which suggests someone is testing the system.
- The abuse rate in the random sample against what the model expects.

#### ⚙️ The technical version, for the interview

**Why this**

The network sees attacks before any single customer does. Graph and sequence signals are costly for attackers to fake. Exploration holdouts are the price of honest labels.

**Where it breaks**

- Exploration lets some fraud through deliberately: budget it.
- Graph features leak if built with future edges.
- Sequence models are heavy at millisecond latency.
- Per-customer models overfit small customers.

**How you'd know it's getting worse**

- Precision at a fixed block rate on matured labels, weekly.
- False-decline complaints.
- New-pattern alerts: novel clusters in the graph, rising scores just under the threshold (probing).
- Holdout fraud rate against the model's estimate.

### 🎤 Say it in the room

> "Fraud breaks three assumptions: labels are late, labels are noisy, and the world reacts to your model. So I train and evaluate only on matured windows, weight or audit noisy labels, and keep a small random holdout of would-be-blocked traffic, corrected with inverse propensity weights. Otherwise the model only ever learns from what it chose to allow. For signals I lean on what's expensive to fake: network-wide velocity, graph features like shared devices and cards and connected components, and sequence models over the event history. LLMs help analysts, not the 20-millisecond path. Then it's an arms race: frequent retraining, drift and probing detection, per-customer thresholds. I'd structure the whole design with the nine-step formula: problem, metrics, MVP, data, features, models, serving, online testing, monitoring."

### Follow-ups they'll ask

How do you pick the threshold?  
From costs: fraud loss avoided against margin lost on false declines and review costs, per segment, revisited as attacks move.

How do you detect a new attack early?  
Unsupervised signals on fresh traffic: new dense graph clusters, shifts in score distributions just under the threshold, spikes in rarely seen feature combinations, and analyst feedback loops.

---
[← Chapter 7](07-experiments.md) · [Contents](../README.md#chapters) · [Chapter 9 →](09-transformers.md)
