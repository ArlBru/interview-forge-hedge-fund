# Interview Forge · Hedge-fund edition

**One system, every question they'll ask, in a different business.** An AI/ML engineering interview course told as a single story: you join *Optional Stopping Capital*, a fictional multi-strategy hedge fund, as its first AI engineer, and build one system end to end. Every interview question shows up at the moment it would in the real build.

This is the companion to the [insurance edition](https://github.com/ArlBru/interview-forge), which tells the same course through a reinsurer's claims problem. Same questions, same maths, same code patterns; a different business model, different data, different failure modes, and a completely new set of muses. The point of two editions: the concepts transfer, and showing that you can re-apply them to a new domain is exactly what interviewers probe.

> 🌐 **Read the interactive course:** [arlbru.github.io/interview-forge-hedge-fund](https://arlbru.github.io/interview-forge-hedge-fund/) (served from [`docs/index.html`](docs/index.html))
> 📖 **Read it here on GitHub:** start at the [Prelude](chapters/00-prelude.md)
> 🗺️ **Find your question:** [question map](questions/README.md) (124 interview questions → chapters)

From [A(rl)I-math](#credits), taught by **Arli Bru**: the mathematics of ML through history, philosophy, art and code.

---

## What's inside

Each chapter follows the same shape:

| Part | What it gives you |
|---|---|
| 🏛️ **The muse** | A story from myth, philosophy, literature or art history, with an original chalk drawing ([`art/`](art)), so the idea has something to hang on to |
| 🖼️ **The painting** (add-on) | A renowned public-domain painting whose scene carries the same idea, sketched in chalk with the model drawn on top: attention lines across *The Last Supper*, a `[MASK]` over Vermeer's hidden Cupid, the `interrupt()` in the gap of *The Creation of Adam* ([`art/paintings/`](art/paintings)) |
| ∑ **The maths** | The equations that matter, explained in plain words |
| 🐍 **The code** | Python that runs, with its real output ([`code/`](code)) |
| ⚖️ **The trade-off card** | *Why this · Where it breaks · How you'd know it's getting worse*, the three things strong candidates always explain |
| 🎤 **Say it in the room** | A 60–90 second spoken answer: definition → how and why → trade-off |
| ❓ **Follow-ups** | The questions interviewers ask next |

The [interactive site](docs/index.html) adds 9 live figures (bias–variance, loss gradients, precision–recall, McNemar, attention with tied weights, PCA, Top-K, value iteration, batching), a searchable design casebook, a flashcard deck with quiz mode, and "I can teach this back" progress tracking.

## The fund's problem, and where each chapter fits

Optional Stopping Capital runs twenty-odd portfolio-manager pods on one balance sheet. It has a million historical earnings events, forty thousand new ones a year, and a risk desk that can hedge or cut only 200 positions a month, while roughly one earnings event in seventy produces a violent overnight gap against the position. The fund is named after Doob's optional stopping theorem: you can't turn a fair game into a winning one just by choosing when to stop. Every chapter opens with a **📁 case file**: the fund's problem at that point, what the chapter does for Optional Stopping, its input → output, and what it hands to the next chapter.

| Stage | What happens | Chapters |
|---|---|---|
| **Ingest** | market data, positions and filings arrive | [Prelude](chapters/00-prelude.md), [Ch. 1](chapters/01-pipeline.md) |
| **Signal & risk** | score the book: which positions could gap? | [Ch. 2](chapters/02-bias.md), [Ch. 3](chapters/03-loss.md), [Ch. 4](chapters/04-classical.md), [Ch. 5](chapters/05-trees.md), [Ch. 6](chapters/06-imbalance.md), [Ch. 7](chapters/07-experiments.md), [Ch. 8](chapters/08-fraud.md) |
| **Read** | understand the filings, research and legal documents | [Ch. 9](chapters/09-transformers.md), [Ch. 10](chapters/10-bert.md), [Ch. 11](chapters/11-llm.md), [Ch. 12](chapters/12-rag.md), [Ch. 13](chapters/13-pdfs.md), [Ch. 14](chapters/14-multimodal.md), [Ch. 15](chapters/15-chunking.md), [Ch. 16](chapters/16-embeddings.md), [Ch. 17](chapters/17-topk.md) |
| **Investigate** | find similar episodes, extract evidence, guard the walls | [Ch. 18](chapters/18-search.md), [Ch. 19](chapters/19-docintel.md), [Ch. 20](chapters/20-guardrails.md), [Ch. 21](chapters/21-degradation.md) |
| **Decide & trade** | hedge, cut or trade, with a human where it matters | [Ch. 22](chapters/22-rl.md), [Ch. 23](chapters/23-posttraining.md), [Ch. 24](chapters/24-agents.md), [Ch. 25](chapters/25-memory.md) |
| **Run & improve** | keep it fast, safe, cheap and accurate in production | [Ch. 26](chapters/26-production.md), [Ch. 27](chapters/27-deploy.md), [Ch. 28](chapters/28-resilience.md), [Ch. 29](chapters/29-concurrency.md) |

### Same concept, two businesses

| Concept | Insurance edition (Bernoulli Re) | Hedge-fund edition (Optional Stopping) |
|---|---|---|
| Rare-event model | Claims leakage, 1 in 70 | Earnings-day gap ≥15%, 1 in 70 |
| Capacity metric | Investigators review 200 claims/month | Risk desk hedges 200 positions/month |
| Leakage trap | Same policyholder on both sides of a split | Look-ahead, survivorship, restated fundamentals |
| Significance | Corrected t-test, McNemar | Plus Sharpe-ratio standard error and deflation |
| Adversaries | Organised claims fraud | Market abuse: spoofing, layering, insider trading |
| RAG corpus | Policy wordings, bordereaux | 10-Ks, broker research, ISDA schedules, PB statements |
| Prompt injection | Forged loss-adjuster report | Planted press release on a news feed |
| Reinforcement learning | Pay, query or refer | Optimal execution: impact vs timing risk |
| Human in the loop | Claims above £50,000 | Orders above $5m notional, plus compliance checks |
| The production bug | Hours sent instead of days | Implied vol sent in basis points instead of percent |

Part V (Chapters 30–33) and the finale turn the finished system into interview practice and your project story.

## Interview loops covered

AI engineering (general) · a core-18 list of common questions (Python, statistics, ML, deep learning, GenAI, MLOps) · PwC AI Engineer · Wipro AI Engineer · Accenture GenAI Engineer · Accenture AI/ML Engineer · Bain AI/ML Engineer · Apple Senior AI/ML Engineer · the Stripe Transaction Risk MLE role (implied questions) · the [AIMLInterviews](https://github.com/alirezadir/AIMLInterviews) and [Agentic-AI-Systems](https://github.com/alirezadir/Agentic-AI-Systems) study guides · a 19-topic AI engineering study map.

## Chapters

| # | Chapter | Questions tagged | Code |
|---|---|---|---|
| | **Prelude** | | |
| Prelude | [Before the first model: the map of machine learning](chapters/00-prelude.md) | 4 | [`code/00-prelude`](code/00-prelude) |
| | **I · The gap-risk model** | | |
| 1 | [Same notebook, two analysts, two different answers](chapters/01-pipeline.md) | 1 | [`code/01-pipeline`](code/01-pipeline) |
| 2 | [The model that aced the past and failed the future](chapters/02-bias.md) | 2 | [`code/02-bias`](code/02-bias) |
| 3 | [Why the confidently wrong model stopped learning](chapters/03-loss.md) | 1 | [`code/03-loss`](code/03-loss) |
| 4 | [The classical toolkit: regression, SVM, KNN and PCA](chapters/04-classical.md) | 3 | [`code/04-classical`](code/04-classical) |
| 5 | [Three forests walk into a risk table](chapters/05-trees.md) | 2 | [`code/05-trees`](code/05-trees) |
| 6 | [98.5% accurate, and it caught nobody](chapters/06-imbalance.md) | 4 | [`code/06-imbalance`](code/06-imbalance) |
| 7 | [Is the new model better, or just luckier?](chapters/07-experiments.md) | 1 | [`code/07-experiments`](code/07-experiments) |
| 8 | [Abuse that fights back: market surveillance, adversaries, late labels and graphs](chapters/08-fraud.md) | 3 | [`code/08-fraud`](code/08-fraud) |
| | **II · The documents** | | |
| 9 | [Reading the earnings calls: attention, and the matrices that must not match](chapters/09-transformers.md) | 4 | [`code/09-transformers`](code/09-transformers) |
| 10 | [BERT, GPT and the three ways to teach a model something](chapters/10-bert.md) | 4 | [`code/10-bert`](code/10-bert) |
| 11 | [Inside a modern LLM: tokens, caches, experts and the temperature dial](chapters/11-llm.md) | 1 | [`code/11-llm`](code/11-llm) |
| 12 | [RAG end to end: the open-book exam](chapters/12-rag.md) | 5 | [`code/12-rag`](code/12-rag) |
| 13 | [Messy PDFs: tables that cross pages and headers that lie](chapters/13-pdfs.md) | 1 | [`code/13-pdfs`](code/13-pdfs) |
| 14 | [Reading the charts: multimodal models](chapters/14-multimodal.md) | 1 | [`code/14-multimodal`](code/14-multimodal) |
| 15 | [Chunking and embedding: where most RAG quality is won](chapters/15-chunking.md) | 7 | [`code/15-chunking`](code/15-chunking) |
| 16 | [Choosing the embedding model and the vector database](chapters/16-embeddings.md) | 2 | – |
| 17 | [Top-K: the dial between missing it and drowning in it](chapters/17-topk.md) | 2 | [`code/17-topk`](code/17-topk) |
| 18 | ["Show me episodes like this one": search and recommendation at scale](chapters/18-search.md) | 1 | [`code/18-search`](code/18-search) |
| 19 | [A document intelligence system that cites its sources](chapters/19-docintel.md) | 5 | [`code/19-docintel`](code/19-docintel) |
| 20 | [The news article that told the AI to buy](chapters/20-guardrails.md) | 5 | [`code/20-guardrails`](code/20-guardrails) |
| 21 | [It worked last month: evaluating and debugging a RAG system](chapters/21-degradation.md) | 6 | [`code/21-degradation`](code/21-degradation) |
| | **III · Decisions and agents** | | |
| 22 | [Learning how to exit a position: reinforcement learning](chapters/22-rl.md) | 1 | [`code/22-rl`](code/22-rl) |
| 23 | [Post-training: from a text predictor to a helpful assistant](chapters/23-posttraining.md) | 1 | [`code/23-posttraining`](code/23-posttraining) |
| 24 | [An agent that knows when to stop and ask](chapters/24-agents.md) | 5 | [`code/24-agents`](code/24-agents) |
| 25 | [Conversational memory: an assistant that remembers what matters](chapters/25-memory.md) | 2 | [`code/25-memory`](code/25-memory) |
| | **IV · Shipping** | | |
| 26 | [Fast, small and ready for the open](chapters/26-production.md) | 4 | [`code/26-production`](code/26-production) |
| 27 | [Deploy it, watch it, and the Monday the accuracy fell](chapters/27-deploy.md) | 4 | [`code/27-deploy`](code/27-deploy) |
| 28 | [When the API says 429: retries, latency and token limits](chapters/28-resilience.md) | 1 | [`code/28-resilience`](code/28-resilience) |
| 29 | [Threads, processes or async: what are you waiting for?](chapters/29-concurrency.md) | 1 | [`code/29-concurrency`](code/29-concurrency) |
| 30 | [The whiteboard round: think out loud, then code](chapters/30-dsa.md) | 4 | [`code/30-dsa`](code/30-dsa) |
| | **V · The sprint** | | |
| 31 | [The coding gym: write it cold, test it, explain it](chapters/31-gym.md) | 2 | [`code/31-gym`](code/31-gym) |
| 32 | [The system design casebook: 46 designs, one method](chapters/32-casebook.md) | 3 | – |
| 33 | [The breadth sprint: 48 quick answers](chapters/33-breadth.md) | 3 | – |
| | **Finale** | | |
| Finale | ["Walk me through a project": tell this one](chapters/99-finale.md) | 7 | [`code/99-finale`](code/99-finale) |

## Run the code

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python code/02-bias/c02_bias_variance.py      # any chapter script runs on its own
pytest -q                                     # runs every script and checks it exits cleanly
```

Every script uses synthetic or generated data, so nothing needs downloading. `code/13-pdfs/c13_pdf.py` takes a PDF path; generate the sample with `python code/_sample/make_pdf.py pb_statement.pdf`.

## Repository layout

```
docs/index.html        the interactive course (GitHub Pages)
chapters/              the course in Markdown, one file per chapter
code/NN-chapter/       runnable Python for each chapter
art/                   the 35 chalk-on-glass muse illustrations (SVG)
art/paintings/         35 annotated sketches after famous paintings (SVG)
questions/             question map: Markdown table + CSV
build/                 sources to regenerate docs/index.html (python build/build.py)
tests/                 pytest smoke tests for every script
```

## Publish the site

Settings → Pages → *Deploy from a branch* → `main` / `docs`. Or use the included workflow in `.github/workflows/pages.yml`. The live site is https://arlbru.github.io/interview-forge-hedge-fund/ once Pages is on.

## Credits

- Course, story, illustrations and code: **Arli Bruma**, [A(rl)I-math](https://arlbru.github.io/math-for-ml-course/).
- Interview questions are as reported by candidates in public posts; the companies are not affiliated with this project and the questions may not reflect their current process.
- Topic and problem lists in Part V draw on [AIMLInterviews](https://github.com/alirezadir/AIMLInterviews) and [Agentic-AI-Systems](https://github.com/alirezadir/Agentic-AI-Systems) by Alireza Dirafzoon (MIT licence). Highly recommended.
- Optional Stopping Capital, its pods, people, agreements and data are fictional. Nothing here is investment advice.

## Licence

Code (`code/`, `tests/`, `build/`): [MIT](LICENSE). Course text and illustrations (`chapters/`, `docs/`, `art/`): [CC BY-NC-SA 4.0](LICENSE-CONTENT.md).
