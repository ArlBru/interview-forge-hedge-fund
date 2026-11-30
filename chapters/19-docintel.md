[← Chapter 18](18-search.md) · [Contents](../README.md#chapters) · [Chapter 20 →](20-guardrails.md)

# Chapter 19 · A document intelligence system that cites its sources

*Asked in: PwC · Stage 2 · Q2 · Wipro · Round 2 · Q2 · Accenture GenAI · R2 · Q8 · Accenture AI/ML · R2 · Q1 · Apple · R2 · Q1*

> Design an enterprise document intelligence system that processes PDFs, extracts information, and answers questions with source citations.

> How would you build a production-ready RAG app for thousands of documents?

> Design an enterprise-grade RAG application, or an architecture for a GenAI application, handling thousands of concurrent queries.

> **📁 The case file · Chapter 19** · fund stage: **Investigate**
>
> **The business problem:** The risk and legal teams want every key term in every derivatives agreement and term sheet extracted, with evidence, and searchable across the whole library.
>
> **What this chapter builds:** A document platform that extracts key terms (the counterparty, the loss level that lets the bank end the contract, the time allowed to fix it) together with the exact quote and page they came from, checks them automatically, sends anything doubtful to a person, and logs every question and answer.
>
> **Goes in → comes out:** The library of agreements → a searchable database of terms, each with its source
>
> **Why it matters to Optional Stopping:** Every figure in a risk report can be traced back to the page it came from.
>
> **Next:** Chapter 20: protecting it from planted instructions.
>
> **My update for the tech lead, in plain language:** *The platform now extracts the bank, the loss level that lets it end the contract, and the time allowed to fix it with the exact quote and page for each figure, checks them automatically and sends doubtful ones to a person. That makes every figure auditable. The trade-off is that some extractions wait for a human, which I think is right for anything that feeds a risk or payment decision.*

Compliance gave us the acceptance test: "Every number the system gives me, I want to click and see the exact place on the exact page it came from." That one sentence shapes the whole design. Provenance isn't a feature added at the end. It's a field carried from parse to answer.

![Pacioli and double-entry bookkeeping](../art/docintel.svg)

> **The muse: Pacioli and double-entry bookkeeping.** In 1494 the friar and mathematician Luca Pacioli published the *Summa de arithmetica*, which included the first printed account of double-entry bookkeeping as Venetian merchants practised it. Every transaction is recorded twice, as a debit and a matching credit, so the books must balance. An error doesn't hide: it shows up as a difference you can trace back to an entry and its source.
>
> **The bridge.** Document intelligence for the fund should be kept like Pacioli's books. Every field extracted from an ISDA or a term sheet, the threshold, the counterparty, the termination event, carries its matching entry: the exact quote and page it came from. Validation checks that the quote really is on that page, that the numbers are in range, and that totals tie. When something doesn't balance, it goes to a human, not to the risk report.

![Sketch after The Syndics of the Drapers' Guild](../art/paintings/docintel.svg)

> **The painting (add-on): *The Syndics of the Drapers' Guild***, Rembrandt van Rijn, 1662, Rijksmuseum, Amsterdam.
>
> The five men are the syndics of the Amsterdam drapers' guild, the inspectors who judged the quality of cloth that dyers produced. Rembrandt shows them at a table draped in a red Turkish rug, with their sample book open in front of them, as though we've just walked in. One is half-rising from his chair. They look at us as if we're the next item to be checked.
>
> **In the picture.** Document intelligence needs syndics. Every field extracted from an ISDA or term sheet is checked against the sample: the exact quote, on the cited page. I've written the fields on their book with their evidence. Anything that doesn't match the cloth goes back for inspection by a human, not onwards to the risk report.

#### Ingestion (event-driven, idempotent)

**Upload or sync**Hash, dedupe, version, ACL

**Route + parse**Layout, OCR, tables, figures (Ch. 10)

**Extract**Schema-first fields with evidence

**Validate**Types, rules, quote-on-page

**Human review**Low confidence only

**Store**SQL fields + chunk index

#### Question answering

**Route**Fact lookup, aggregate or open question

**Retrieve**Hybrid + ACL + latest version

**Rerank**

**Answer**Numbered sources

**Verify**Citation → page + bounding box

**Audit log**

- **Ingestion at scale.** An object store plus a queue (SQS, Service Bus, Kafka) and stateless parse workers that autoscale on queue depth. Each step is idempotent and keyed by file hash, so retries are safe. Failed documents go to a dead-letter queue with the reason.
- **Extraction.** Schema-first: define the fields (counterparty, termination events, thresholds, dates) as a typed model, and have the LLM or document-AI fill it with an *evidence quote and page* for each field. Validate types and business rules, and check the quote really appears on that page. Failures go to retry-with-errors, then to human review.
- **Two stores, two kinds of question.** Extracted fields go to SQL ("which ISDAs have a NAV trigger below 30%?" is a query, not a retrieval). Chunks go to a hybrid index for open questions. A router decides which, or calls both.
- **Citations.** Every chunk keeps doc ID, version, page and bounding box. The answer cites \[n\], the UI highlights the box on the page, and uncited sentences are rejected or flagged.
- **Enterprise concerns.** ACLs enforced at retrieval time (never trust the LLM to withhold), information barriers (research that a pod may not see), PII handling, data residency, encryption, an audit trail of question, sources, answer and model version, and retention policies.
- **Production-ready, for thousands of documents.** Incremental re-indexing, a versioned embedding model, a golden-set evaluation in CI, caching of frequent questions, rate limiting, cost tracking per tenant, dashboards for parse failures, retrieval recall and faithfulness, and a feedback button wired into the eval set.

### Thousands of concurrent queries

- Stateless async API servers behind a load balancer, autoscaled on concurrency and queue depth. Each request is mostly waiting on I/O, so async throughout (Chapter 29).
- Vector and search indexes replicated for reads and sharded by tenant or collection. Embedding of queries batched on GPU workers, and caches for frequent queries and embeddings.
- An LLM gateway: rate limiting per tenant, retries and fallbacks (Chapter 28), model routing to cut cost (Chapter 26), streaming responses, token accounting.
- Back-pressure and graceful degradation: when the LLM tier saturates, return ranked documents without a generated answer instead of timing out.
- Load-test to the p99 SLO, then add headroom: about 70% utilisation (Chapter 26).

### The code: extraction that must prove itself

```python
# Document intelligence: schema-first extraction where every field carries its evidence
import json
from pydantic import BaseModel, Field, ValidationError, field_validator

class Evidence(BaseModel):
    page: int = Field(ge=1)
    quote: str = Field(min_length=3)          # verbatim span from the page

class IsdaFields(BaseModel):
    agreement_id: str = Field(pattern=r"^ISDA-\d{5}$")
    counterparty: str
    nav_trigger_pct: float = Field(ge=0, le=100)
    evidence: dict[str, Evidence]             # one Evidence per extracted field

    @field_validator("counterparty")
    @classmethod
    def known_counterparty(cls, v):
        if v not in {"Goldman Sachs", "Morgan Stanley", "JPMorgan", "Barclays"}:
            raise ValueError(f"unknown counterparty {v!r}")
        return v

def validate(llm_json: str, pages: dict[int, str]):
    """Parse, type-check, then prove each quote exists on the cited page."""
    try:
        rec = IsdaFields.model_validate_json(llm_json)
    except ValidationError as e:
        return None, [err["msg"] for err in e.errors()]           # -> retry with the errors
    missing = [f for f, ev in rec.evidence.items() if ev.quote not in pages.get(ev.page, "")]
    return (rec, []) if not missing else (None, [f"unsupported: {m}" for m in missing])

pages = {1: "| ISDA-00007 | Morgan Stanley | NAV decline trigger | 25.0% in one month |"}
good = {"agreement_id": "ISDA-00007", "counterparty": "Morgan Stanley", "nav_trigger_pct": 25.0,
        "evidence": {"nav_trigger_pct": {"page": 1, "quote": "25.0%"}, "counterparty": {"page": 1, "quote": "Morgan Stanley"}}}
bad = {**good, "nav_trigger_pct": 35.0, "evidence": {"nav_trigger_pct": {"page": 1, "quote": "35.0%"}}}
print(validate(json.dumps(good), pages)[0])
print(validate(json.dumps(bad), pages)[1])            # hallucinated number caught -> human queue
print(validate(json.dumps({**good, "counterparty": "Lehman Brothers"}), pages)[1])
```

📄 [`code/19-docintel/c21_docintel.py`](../code/19-docintel/c21_docintel.py). Output when run:

    agreement_id='ISDA-00007' counterparty='Morgan Stanley' nav_trigger_pct=25.0 evidence={'nav_trigger_pct': Evidence(page=1, quote='25.0%'), 'counterparty': Evidence(page=1, quote='Morgan Stanley')}
    ['unsupported: nav_trigger_pct']
    ["Value error, unknown counterparty 'Lehman Brothers'"]

### ⚖️ The trade-off card

**Why this**

Extracting each fact with its quote turns "the model said so" into "page 4 says so". Keeping structured facts in a database and documents in search answers both lookup and total questions properly.

**Where it breaks**

- Totals calculated across pages have no single quote, so reference the table instead.
- Evidence that's reworded fails exact-match checks, so allow close matches.
- The queue of items waiting for human review grows faster than people can clear it.

**How you'd know it's getting worse**

- Accuracy of extracted facts on a checked sample.
- How often checks fail, by document type.
- The size and age of the human-review queue.
- Whether users find the highlighted evidence really supports the answer.

#### ⚙️ The technical version, for the interview

**Why this**

Typed extraction plus evidence turns "the model said so" into "page 4 says so". Splitting SQL from retrieval answers both lookup and aggregate questions properly.

**Where it breaks**

- Values computed across pages, like totals, have no single quote: cite the table instead.
- Paraphrased evidence fails exact-match checks: use fuzzy matching with a threshold.
- The human-review queue grows faster than reviewers can clear it.

**How you'd know it's getting worse**

- Field-level accuracy on a labelled sample.
- Validation failure rate per template.
- Review-queue size and age.
- Citation click-through ("did the highlight support it?").
- Dead-letter volume.

### 🎤 Say it in the room

> "I design around provenance. Ingestion is event-driven: files land in object storage, a queue fans out to autoscaling parse workers that are idempotent by file hash, and failures go to a dead-letter queue. Parsing routes documents to layout parsers, OCR or vision models, and emits typed blocks with page and bounding box. Extraction is schema-first: an LLM fills a Pydantic model with an evidence quote and page per field. I validate types and business rules, check that the quote is really on that page, and send low-confidence cases to human review. Fields go to SQL for aggregate questions, chunks go to a hybrid index for open ones, and a router picks. Answers cite numbered sources mapped to page highlights. Permissions are enforced in retrieval, everything is audit-logged, and a golden set runs in CI so quality is measured, not hoped for."

### Follow-ups they'll ask

How do you handle document versions?  
Version metadata on every chunk, a "latest effective version" filter by default, and an explicit "as at date" query for history.

How do you measure extraction quality?  
A labelled sample per template, with field-level precision and recall and exact or tolerance match for numbers. Track it per document type, because averages hide broken templates.

---
[← Chapter 18](18-search.md) · [Contents](../README.md#chapters) · [Chapter 20 →](20-guardrails.md)
