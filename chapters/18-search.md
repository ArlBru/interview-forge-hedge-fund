[← Chapter 17](17-topk.md) · [Contents](../README.md#chapters) · [Chapter 19 →](19-docintel.md)

# Chapter 18 · "Show me episodes like this one": search and recommendation at scale

*Asked in: AI Eng · Round 2 · Q2*

> Design a scalable recommendation or search system. Explain data ingestion, feature engineering, model selection, online inference, and monitoring.

> **📁 The case file · Chapter 18** · fund stage: **Investigate**
>
> **The business problem:** Portfolio managers want one button that shows the ten most similar past market situations and how they turned out.
>
> **What this chapter builds:** A similar-events search: a fast first pass narrows millions of past events to a shortlist, a more careful step ranks it, and the system learns from which results the portfolio managers actually use.
>
> **Goes in → comes out:** A current holding or event → similar past situations and their outcomes
>
> **Why it matters to Optional Stopping:** Decisions are informed by how comparable situations played out.
>
> **Next:** Chapter 19: the document platform.
>
> **My update for the tech lead, in plain language:** *I've built the 'show me similar past market situations' search: a quick first pass to shortlist, then a careful ranking, and it learns from what users actually open. The risk is that it only ever shows what it already shows, so a small share of results is deliberately varied so it keeps learning.*

PMs asked for one button: open a position or a market event, see the ten most similar past episodes (similar company, similar setup, similar news) and how they played out. It's a search system and a recommender at the same time, and the design is the industry-standard funnel: cheap and wide first, expensive and precise last.

![Plutarch's Parallel Lives](../art/search.svg)

> **The muse: Plutarch's Parallel Lives.** Around 100 AD, Plutarch wrote his *Parallel Lives*: biographies in pairs, a famous Greek alongside a famous Roman, Alexander with Julius Caesar, Demosthenes with Cicero. The point of the pairing was comparison. Seeing how two similar men acted in similar situations, and how their stories ended, taught more about character than either life alone.
>
> **The bridge.** That's what PMs asked for: open a position and see the ten most similar past episodes, a similar company, a similar setup, a similar headline, and how each one played out. The craft is in defining "similar": retrieve cheaply from millions with embeddings and filters, rank precisely with richer features, and learn from what PMs open. A history rhymes only if you've indexed it.

![Sketch after A Rake's Progress](../art/paintings/search.svg)

> **The painting (add-on): *A Rake's Progress***, William Hogarth, 1732–34, Sir John Soane's Museum, London.
>
> Hogarth told stories in series. In eight paintings, young Tom Rakewell inherits a fortune, squanders it on fashion, gambling and a high-society marriage, lands in a debtors' prison and ends in Bedlam. People read the series like a novel, recognising the stages and knowing where they lead. It was so popular that Hogarth pushed for a law to protect engravings from piracy.
>
> **In the picture.** Similar-episode search is Hogarth for markets. A PM shows today's setup (a crowded short before earnings, a guidance cut, a sector sell-off), and the system finds past scenes that looked like it and shows how those stories ended. I've highlighted the matches. The craft is in defining which scenes count as similar, and in learning from which ones the PMs open.

#### Offline and near-line

**Ingest**Market and research data change-data-capture to the lake; click and "useful" events via Kafka

**Features**Feature store, online and offline in sync

**Train**Two-tower retriever and ranker

**Index**Item embeddings into ANN

#### Online, about 150 ms p99

**Query**Position, user, filters

**Candidates**ANN + BM25, about 500

**Rank**GBDT or cross-encoder, top 50

**Re-rank**Diversity, permissions, freshness

**Serve + log**Impressions for training

- **Data ingestion.** Batch: events, prices and what happened next, via change-data-capture into Parquet. Streaming: impressions, clicks, "this helped" feedback, via Kafka. Log what was *shown*, not just what was clicked, or you can't learn from non-clicks.
- **Feature engineering.** Episode features (sector, size, volatility regime, event type), text embeddings of notes (Chapters 7 and 12), behavioural features (what this PM opens), recency. A feature store gives point-in-time-correct training data and the same values online, which avoids training-serving skew.
- **Model selection.** Stage 1, retrieval: a two-tower model (query tower, item tower) trained with in-batch negatives, plus BM25 for exact identifiers. Stage 2, ranking: LightGBM with a LambdaMART objective, or a cross-encoder, over rich features. Stage 3, business re-ranking: MMR diversity, ACL filtering, de-duplication.
- **Online inference.** Precompute item embeddings, cache query embeddings, ANN (HNSW) in memory, fetch features in batch from the online store, and give each stage a latency budget with a fallback (popular or recent items) if a stage times out.
- **Cold start.** New events and newly listed companies have no interactions, so content features and text embeddings carry them. New users get segment defaults.

### The maths

    score(q, i) = ⟨f_θ(q), g_φ(i)⟩   L = −(1/B) Σ_b log [ exp(s_bb/τ) / Σ_j exp(s_bj/τ) ]

*The two-tower model with in-batch softmax: every other item in the batch is a free negative. Because the score is a dot product, it's ANN-searchable.*

    NDCG@k = DCG@k / IDCG@k,   DCG@k = Σᵢ (2^relᵢ − 1) / log₂(i + 1)

*Offline ranking quality. Online, measure click-through, time to resolution and "useful" rate.*

### The code

```python
# Chapter 8: two-tower retrieval with in-batch negatives, then top-k search
import numpy as np
rng = np.random.default_rng(8)
n_episodes, d_in, d = 20_000, 32, 16
items = rng.normal(size=(n_episodes, d_in))

W_q = rng.normal(size=(d_in, d)) / np.sqrt(d_in)   # query tower (one layer here)
W_i = rng.normal(size=(d_in, d)) / np.sqrt(d_in)   # item tower

def embed(x, W):
    e = x @ W
    return e / np.linalg.norm(e, axis=1, keepdims=True)   # unit vectors: dot = cosine

def in_batch_softmax_loss(q, i, tau=0.05):
    """Row b's positive is item b; the other items in the batch are its negatives."""
    logits = q @ i.T / tau
    logits -= logits.max(1, keepdims=True)
    log_p = logits - np.log(np.exp(logits).sum(1, keepdims=True))
    return -np.mean(np.diag(log_p))

batch = rng.choice(n_episodes, 256, replace=False)
queries = items[batch] + rng.normal(0, 0.3, size=(256, d_in))   # noisy "similar episode"
untrained = in_batch_softmax_loss(embed(queries, W_q), embed(items[batch], W_i))
aligned = in_batch_softmax_loss(embed(queries, W_i), embed(items[batch], W_i))
print(f"in-batch loss  untrained towers {untrained:.2f}   aligned towers {aligned:.2f}")

index = embed(items, W_i)                     # built offline, refreshed in batch
def top_k(query_vec, k=5):
    scores = index @ query_vec                # exact search; use HNSW/FAISS at scale
    top = np.argpartition(-scores, k)[:k]     # O(N) selection, not an O(N log N) sort
    return top[np.argsort(-scores[top])]

q = embed(items[[123]] + 0.05 * rng.normal(size=(1, d_in)), W_i)[0]
print("nearest episodes to EPI-123:", top_k(q))
```

📄 [`code/18-search/c08_search.py`](../code/18-search/c08_search.py). Output when run:

    in-batch loss  untrained towers 13.43   aligned towers 0.04
    nearest episodes to EPI-123: [  123 18103  2028 10191 13588]

### ⚖️ The trade-off card

**Why this**

Each stage spends effort where it matters: a cheap search across millions of items, then a careful ranking of a few hundred.

**Where it breaks**

- The system only learns from what it showed, so it should occasionally show something different.
- People click what's at the top regardless of quality.
- The fast first stage misses subtle matches, which is why the ranking stage exists.
- Search indexes that aren't kept up to date.

**How you'd know it's getting worse**

- Response time at each stage, and how often it falls back.
- Changes in the incoming data.
- Quality in testing versus how often users find results useful.
- An alert when real-world results drift away from test results.

#### ⚙️ The technical version, for the interview

**Why this**

A funnel lets each stage spend compute where it matters: cheap ANN over millions of items, then expensive models over hundreds. Two towers make retrieval a dot product, so it's indexable.

**Where it breaks**

- Feedback loops: the system only learns from what it showed, so log propensities and explore a little.
- Position bias in clicks.
- Two towers can't model fine query–item interactions, which is why the ranker exists.
- Stale indexes.

**How you'd know it's getting worse**

- System: p99 latency per stage, timeouts and fallback rate.
- Data: feature PSI, null rates, embedding drift.
- Model: offline recall@k and NDCG on a fresh holdout; online CTR and "useful" rate by segment.
- Alert on a widening gap between online and offline.

### 🎤 Say it in the room

> "I'd build a multi-stage funnel. Ingestion: batch change-data-capture of the catalogue and outcomes into the lake, plus streaming interaction events, including impressions, through Kafka. Features: content, text embeddings, behaviour and recency, served from a feature store so training and serving match. Models: a two-tower retriever trained with in-batch negatives, plus BM25, for about 500 candidates from an ANN index. Then a LightGBM LambdaMART or cross-encoder ranker, then business re-ranking for diversity and permissions. Online: precomputed embeddings, cached queries, per-stage latency budgets and fallbacks, about 150 ms at p99. Monitoring at three levels: system latency, data drift with PSI, and model quality with offline NDCG and online CTR by segment. And I'd watch for feedback loops, because a recommender only learns from what it chose to show."

### Follow-ups they'll ask

How do you handle 10× traffic?  
Shard the ANN index, replicate the ranker horizontally, cache popular queries, and degrade gracefully by skipping the expensive re-ranker under load.

How do you evaluate before going online?  
A time-based holdout with recall@k and NDCG, replaying logged traffic, then an A/B test with guardrails (Chapter 7).

---
[← Chapter 17](17-topk.md) · [Contents](../README.md#chapters) · [Chapter 19 →](19-docintel.md)
