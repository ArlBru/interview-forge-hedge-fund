# The words, explained

Every technical term in the course, in plain English. Each entry has a story within the story: Rosa's corner bakery, a small business with the same problems as a large AI system.

[A/B test and shadow mode](#g-abtest) · [Accuracy, and why it misleads on rare events](#g-accuracy) · [Activation function (ReLU) and residual connections](#g-activation) · [AI agent, tools and human-in-the-loop](#g-agent) · [API, service and rate limit](#g-api) · [Approximate nearest neighbour search (ANN, HNSW, IVF-PQ, DiskANN)](#g-ann) · [Attention heads, layers and parameters](#g-multihead) · [Autoregressive generation](#g-autoregressive) · [Back-test](#g-backtest) · [Bagging, leaves, splits and Gini](#g-bagging) · [Batching](#g-batching) · [BERT and GPT (two kinds of language model)](#g-bert) · [Bias and variance](#g-biasvar) · [Brier score and reliability diagram](#g-brier) · [Caching](#g-cache) · [Calibration](#g-calibration) · [Checkpoint and durable state](#g-checkpoint) · [Chunking](#g-chunk) · [CI/CD, tests and regression suites](#g-cicd) · [Class imbalance (rare events)](#g-imbalance) · [Classification and regression](#g-classreg) · [CLIP and contrastive learning](#g-clip) · [Clustering and anomaly detection](#g-clustering) · [Concurrency, async and parallel processing](#g-concurrency) · [Confidence interval and standard error](#g-ci) · [Context engineering and harness](#g-contexteng) · [Context window](#g-context) · [Contextual bandit](#g-bandit) · [Conversational memory](#g-memory) · [Convolution (CNN)](#g-cnn) · [Cosine similarity and dot product](#g-cosine) · [CrewAI, AutoGen and Temporal](#g-otherframeworks) · [Cross-encoder and bi-encoder (two towers)](#g-crossenc) · [Cross-validation](#g-crossval) · [Data leakage](#g-leakage) · [Dataset and snapshot](#g-dataset) · [Dead-letter queue, outbox, lease and heartbeat](#g-deadletter) · [Decision trees, random forests and gradient boosting](#g-trees) · [Deployment, container and Docker](#g-deploy) · [Diffusion, flow matching and classifier-free guidance](#g-diffusion) · [Double descent](#g-doubledescent) · [Drift](#g-drift) · [Drift tests: PSI and KS test](#g-drifttests) · [Dropout, label smoothing and normalisation](#g-dropout) · [Early stopping](#g-earlystop) · [Embedding](#g-embedding) · [Encoder and decoder models](#g-encdec) · [Encoder, vision encoder and projector](#g-encoders) · [Exploration, propensity and inverse propensity weighting](#g-exploration) · [F1 score and confusion matrix](#g-f1) · [Factors, alpha and beta](#g-factor) · [Fairness and proxy features](#g-fairness) · [Faithfulness and LLM-as-judge](#g-faithful) · [Fallback](#g-fallback) · [FastAPI, Pydantic, uvicorn, schema and JSON](#g-webstack) · [Feature](#g-feature) · [Feature importance and SHAP](#g-shap) · [Feature store and training-serving skew](#g-featurestore) · [Flamingo-style model (cross-attention into a frozen LLM)](#g-flamingo) · [Fusion: early, late and cross-attention](#g-fusion) · [Gaussian, Poisson and Bernoulli distributions](#g-distributions) · [Golden set (evaluation set)](#g-golden) · [GPU and CPU](#g-gpu) · [GQA and MQA (sharing the attention memory)](#g-gqa) · [Guardrails](#g-guardrails) · [Hallucination](#g-hallucination) · [Hashing](#g-hashing) · [Heap, hash map, LRU cache, union-find and Big-O](#g-dsa) · [Hypothesis and null hypothesis](#g-hypothesis) · [Idempotency](#g-idempotency) · [Implied volatility and basis points](#g-impliedvol) · [Information barrier](#g-barrier) · [Instruction tuning](#g-instructiontuning) · [ISDA agreement](#g-isda) · [Kafka, change-data-capture and Parquet](#g-streaming) · [KL divergence (KL penalty)](#g-kl) · [Knowledge graph and multi-hop questions](#g-kg) · [Kubernetes, autoscaling and replicas](#g-k8s) · [KV cache](#g-kvcache) · [Label (outcome)](#g-label) · [LangChain, LangGraph and LCEL](#g-langgraph) · [Large language model (LLM)](#g-llm) · [Latency](#g-latency) · [Learning rate, epoch, optimiser (SGD, Adam)](#g-optimiser) · [Likelihood, MLE and MAP](#g-likelihood) · [Little's law and utilisation](#g-littleslaw) · [Logistic regression, ridge and lasso](#g-lr) · [Long/short, multi-strategy and portfolio manager (PM)](#g-msci) · [Look-ahead bias](#g-lookahead) · [Loss function (scoring the model's mistakes)](#g-loss) · [Machine learning, AI and deep learning](#g-ml) · [Market abuse: spoofing and layering](#g-spoofing) · [Market impact and implementation shortfall](#g-impact) · [McNemar's test, corrected t-test and bootstrap](#g-mcnemar) · [MCP and A2A](#g-mcp) · [Mixture of experts (MoE)](#g-moe) · [Model routing](#g-routing) · [Monitoring and alerts](#g-monitoring) · [Multimodal model, OCR and vision-language model](#g-multimodal) · [Multiple comparisons (Holm, Bonferroni, deflated Sharpe)](#g-multiple) · [NAV (net asset value)](#g-nav) · [Neural network](#g-neural) · [Observability, tracing, SLO and error budget](#g-observability) · [Omni (natively multimodal) model](#g-omni) · [Outliers, z-score and IQR](#g-outliers) · [Overfitting (memorising)](#g-overfitting) · [Oversampling (SMOTE), class weights and focal loss](#g-smote) · [p99 (the slowest 1%)](#g-p99) · [Parent–child retrieval, overlap and breadcrumbs](#g-parentchild) · [Parsing](#g-parse) · [PII, ACLs, data residency and audit trail](#g-pii) · [Positional encoding (RoPE, ALiBi)](#g-positional) · [Pre-training, fine-tuning and LoRA](#g-pretrain) · [Precision and recall](#g-precrec) · [Prefill and decode](#g-prefill) · [Probability score and threshold (cut-off)](#g-score) · [Prompt and prompt engineering](#g-prompt) · [Prompt injection](#g-injection) · [Quantisation and distillation](#g-quantisation) · [Query rewriting, multi-query and HyDE](#g-hyde) · [Queue](#g-queue) · [Ranking metrics: recall@k, NDCG, CTR](#g-ndcg) · [ReAct, function calling and structured output](#g-react) · [Reciprocal rank fusion (RRF)](#g-rrf) · [Red-teaming and jailbreaks](#g-redteam) · [Regularisation](#g-regularisation) · [Reinforcement learning, reward and policy](#g-rl) · [Reranker and top-k](#g-rerank) · [Reservoir sampling, Count-Min and Misra–Gries](#g-sketch) · [Results announcement, 10-K and broker research](#g-earnings) · [Retraining](#g-retrain) · [Retrieval-augmented generation (RAG)](#g-rag) · [Retry, backoff and circuit breaker](#g-retry) · [Reward hacking and sycophancy](#g-rewardhack) · [RLHF, reward model, PPO, DPO and GRPO](#g-rlhf) · [ROC-AUC and PR-AUC](#g-auc) · [Rollback, blue-green and canary releases](#g-rollback) · [Sampling, top-k, top-p and beam search](#g-sampling) · [Sandbox and kill switch](#g-sandbox) · [Scaling, normalising, encoding and imputation](#g-preprocessing) · [Search by meaning and keyword search (hybrid search)](#g-semantic) · [Sharpe ratio](#g-sharpe) · [Short interest and gap risk](#g-shortinterest) · [Softmax, sigmoid and logits](#g-softmax) · [Speculative decoding](#g-speculative) · [States, actions, value function, Bellman equation, Q-learning](#g-mdp) · [Statistical (classical) models: regression, GLMs, PCA](#g-classical) · [Statistical significance and p-value](#g-significance) · [Stratified sampling and splits](#g-stratified) · [Supervised and unsupervised learning](#g-supervised) · [Survivorship bias](#g-survivorship) · [SVM, KNN, naive Bayes and kernels](#g-svmknn) · [t-SNE, ICA, Gaussian mixtures and LDA](#g-unsup) · [Taint tracking, CaMeL and least privilege](#g-taint) · [Temperature](#g-temperature) · [TF-IDF](#g-tfidf) · [Threads, processes and the GIL](#g-threads) · [Throughput](#g-throughput) · [Token](#g-token) · [Tokenizer and BPE](#g-bpe) · [Training, gradient and backpropagation](#g-gradient) · [Training, validation and test data](#g-split) · [Transformer and attention](#g-transformer) · [Value-at-risk](#g-var) · [Vanishing and exploding gradients, numerical stability](#g-vanishing) · [Variance, covariance and eigenvectors](#g-covariance) · [Vector database and index](#g-vectordb) · [Vision-language model (VLM) and visual tokens](#g-vlm) · [Vision-language-action (VLA) model](#g-vla) · [VWAP, TWAP and Almgren–Chriss](#g-vwap) · [Zero-shot, few-shot](#g-zeroshot)

## Data and testing

<a id="g-dataset"></a>
### Dataset and snapshot

**A dataset is a table of past records the computer learns from. A snapshot is a copy of that table frozen at one moment, saved with its date, so it can never change afterwards.**

*At Rosa's bakery:* Rosa runs a corner bakery. Every evening she photographs the sales book before her nephew 'tidies it up'. When she later asks why croissant sales looked so good last March, she can open the photo from that night, not the tidied version.

*At Optional Stopping:* Optional Stopping keeps a dated copy of prices and company figures exactly as they looked on each day, because data suppliers quietly correct history.

*Why it matters:* If the data underneath a result can change, nobody can check the result. Snapshots make every number auditable.

<a id="g-feature"></a>
### Feature

**One piece of information about each case that the model can use, such as an amount, a date or a count. A model's inputs are its features.**

*At Rosa's bakery:* To guess how many loaves to bake, Rosa looks at the day of the week, the weather forecast and whether there's a football match. Those three things are her features.

*At Optional Stopping:* For a holding: how many investors are betting against the stock, how much the options market expects it to move, and how often management has cut its forecasts.

*Why it matters:* A model can only learn from the features it's given. Choosing good ones usually matters more than choosing a clever model.

<a id="g-label"></a>
### Label (outcome)

**The answer we want the model to predict, recorded for past cases: what actually happened.**

*At Rosa's bakery:* Next to each day in her book, Rosa writes whether she sold out or had bread left over. That note is the label her nephew's spreadsheet tries to predict.

*At Optional Stopping:* Whether a holding fell 15% or more after a results announcement. It's only known once the announcement has happened.

*Why it matters:* Labels are expensive and slow to arrive. Many problems in the course come from labels that are late, missing or wrong.

<a id="g-split"></a>
### Training, validation and test data

**Past data is divided into three parts: one to learn from (training), one to tune settings on (validation), and one kept locked away to give an honest final score (test).**

*At Rosa's bakery:* Rosa's nephew is learning to predict sales. She lets him study January to September, check his method on October, and only at the very end shows him November, which he has never seen. If he had seen November while practising, his 'prediction' would just be memory.

*At Optional Stopping:* Data is split by time: learn from older years, test on later ones, with a gap between them so nothing overlaps.

*Why it matters:* A test score is only meaningful if the model has never seen the test data. Otherwise it measures memory, not skill.

<a id="g-leakage"></a>
### Data leakage

**When information that won't be available at prediction time sneaks into training, so the model looks far better in testing than it will in real life.**

*At Rosa's bakery:* Rosa's nephew proudly predicts sales perfectly, until she notices his spreadsheet includes a column called 'loaves thrown away'. That's only known after the day ends. In the morning, when the prediction is needed, it doesn't exist.

*At Optional Stopping:* Using company figures that were corrected months later, instead of the figures known on the day, is leakage from the future.

*Why it matters:* Leakage is the most common reason a model that looked brilliant fails on day one in production.

<a id="g-lookahead"></a>
### Look-ahead bias

**A form of data leakage in investing: a back-test accidentally uses information that wasn't yet available on the date of the decision.**

*At Rosa's bakery:* Rosa's nephew 'proves' his ordering rule would have saved money last year, but he used the weather actually recorded each day, not the forecast available the night before.

*At Optional Stopping:* A back-test buys a stock on 1 March using quarterly figures that were only published on 15 March.

*Why it matters:* It makes strategies look profitable that would have lost money. It's one of the first things a risk committee checks.

<a id="g-survivorship"></a>
### Survivorship bias

**Drawing conclusions only from the cases that survived, because the failures dropped out of the data.**

*At Rosa's bakery:* Rosa reads that every bakery on the high street has been open for over twenty years and concludes bakeries are safe businesses. She's forgotten the twelve that closed and are no longer on the street to count.

*At Optional Stopping:* A database of today's listed companies leaves out every firm that went bust, which makes past returns look better than they were.

*Why it matters:* It systematically flatters results. The fix is to keep the failures in the data.

<a id="g-backtest"></a>
### Back-test

**Running a trading strategy or model on historical data to see how it would have performed.**

*At Rosa's bakery:* Before changing her ordering rule, Rosa replays last year's sales book through the new rule, day by day, to see how much bread it would have wasted.

*At Optional Stopping:* Before giving a new strategy money, the fund replays it through ten years of past prices.

*Why it matters:* Back-tests are essential but easy to fool, through look-ahead bias, survivorship bias and trying too many versions.

<a id="g-overfitting"></a>
### Overfitting (memorising)

**When a model learns the quirks of its training data so closely that it fails on new data. It has memorised rather than learned.**

*At Rosa's bakery:* Rosa's nephew notices that in the training months, sales were high on every day whose date contains a 7. His rule fits last year perfectly and is useless next year.

*At Optional Stopping:* Trying 32 versions of a strategy and keeping the best is a form of overfitting: the winner is often just the luckiest.

*Why it matters:* An overfit model gives false confidence. The defence is always testing on data the model has never seen.

<a id="g-biasvar"></a>
### Bias and variance

**Two opposite ways a model can be wrong. High bias: too simple, missing real patterns. High variance: too sensitive, chasing noise. Good models balance the two.**

*At Rosa's bakery:* Rosa's first rule, 'always bake 100 loaves', ignores everything (high bias). Her nephew's rule changes wildly with every rainy Tuesday (high variance). The best rule sits in between.

*At Optional Stopping:* 'Every stock is equally risky' is high-bias; a model that reacts to each day's noise is high-variance.

*Why it matters:* Knowing which problem you have tells you the fix: a more capable model for bias, more data or simplification for variance.

<a id="g-regularisation"></a>
### Regularisation

**Deliberately limiting how complicated a model can become, so it learns general patterns rather than noise.**

*At Rosa's bakery:* Rosa tells her nephew his ordering rule may use at most three factors. It's slightly less precise on last year, and much better next year.

*At Optional Stopping:* Capping how much weight any single factor can carry in the risk model.

*Why it matters:* It's the standard cure for overfitting.

<a id="g-crossval"></a>
### Cross-validation

**Testing a model several times on different slices of the data and averaging, so one lucky or unlucky slice doesn't decide the result.**

*At Rosa's bakery:* Instead of judging her nephew on November alone, Rosa tests him on each month in turn and looks at the average.

*At Optional Stopping:* Testing a strategy over several separate periods, in time order.

*Why it matters:* It turns a single noisy score into a reliable one.

<a id="g-significance"></a>
### Statistical significance and p-value

**A way to judge whether a difference is real or could easily be chance. The p-value is the probability of seeing a difference this large if there were really no difference.**

*At Rosa's bakery:* Rosa's new sourdough sold 3 more loaves than the old one last week. Is it better, or was it just a sunny week? If such a gap happens by chance one week in three, she shouldn't change her recipe on that evidence.

*At Optional Stopping:* Checking whether a strategy's past returns are distinguishable from luck, after allowing for how many strategies were tried.

*Why it matters:* It stops organisations changing course on a fluke.

<a id="g-abtest"></a>
### A/B test and shadow mode

**An A/B test runs the old and new versions side by side on real traffic and compares outcomes. Shadow mode runs the new version silently alongside the old one, without acting on its answers.**

*At Rosa's bakery:* Rosa sells the new sourdough on Mondays, Wednesdays and Fridays and the old one on the other days for a month. Before that, she baked a few new loaves just to taste, without selling them: shadow mode.

*At Optional Stopping:* A new strategy is traded on paper, or with tiny amounts, before it receives real capital.

*Why it matters:* It's the last and strongest proof that a change helps, in real conditions.

<a id="g-golden"></a>
### Golden set (evaluation set)

**A fixed collection of test questions with known correct answers, used to measure an AI system every time something changes.**

*At Rosa's bakery:* Rosa keeps ten 'test customers' whose usual orders she knows by heart. Whenever she trains a new assistant, she checks whether they serve those ten correctly.

*At Optional Stopping:* 300 questions about company reports and legal agreements with answers checked by analysts and lawyers.

*Why it matters:* Without a golden set, quality is opinion. With one, it's a number you can track.

<a id="g-preprocessing"></a>
### Scaling, normalising, encoding and imputation

**Preparing data before modelling. Scaling or standardising puts numbers on comparable scales; encoding turns categories (like 'sector') into numbers; imputation fills in missing values sensibly.**

*At Rosa's bakery:* Rosa's ingredients come in grams, cups and pinches; she converts them all to grams before comparing recipes (scaling). For a missing quantity, she uses the usual amount and notes that it was missing (imputation).

*At Optional Stopping:* Applied to every dataset before training, using statistics from the training data only.

*Why it matters:* Wrong preparation can quietly break models or leak information.

## Models and learning

<a id="g-ml"></a>
### Machine learning, AI and deep learning

**AI is the broad goal of computers doing tasks that need judgement. Machine learning is the main way to get there: learning patterns from examples instead of following hand-written rules. Deep learning is machine learning with very large layered models, used for text, images and sound.**

*At Rosa's bakery:* Rosa could write a rule book for her new assistant (traditional software), or let him watch a thousand customers and learn what they usually want (machine learning). Teaching him to recognise every pastry from a photo would need deep learning.

*At Optional Stopping:* Risk scoring is machine learning; reading results-call transcripts and charts uses deep learning.

*Why it matters:* Knowing which one a problem needs avoids paying for heavy AI where a simple method will do.

<a id="g-supervised"></a>
### Supervised and unsupervised learning

**Supervised learning learns from past examples where the right answer is known. Unsupervised learning looks for structure, such as groups or oddities, when no answers are recorded.**

*At Rosa's bakery:* Rosa can teach her assistant from receipts that say what each customer ordered (supervised), or ask him to sort the regulars into natural groups on his own: early commuters, school-run parents, weekend families (unsupervised).

*At Optional Stopping:* Predicting sharp falls from past announcements is supervised; spotting unusual trading with no confirmed cases is unsupervised.

*Why it matters:* If you have reliable past answers, use them. If you don't, unsupervised methods help decide what to look at first.

<a id="g-classreg"></a>
### Classification and regression

**Classification predicts a category (yes or no, fraud or not). Regression predicts a number (how much, how many).**

*At Rosa's bakery:* 'Will we sell out of croissants today?' is classification. 'How many croissants will we sell?' is regression.

*At Optional Stopping:* Whether a holding will fall 15% or more (classification); how far it will move (regression).

*Why it matters:* The type of question decides the type of model and the way it's scored.

<a id="g-trees"></a>
### Decision trees, random forests and gradient boosting

**A decision tree is a flowchart of yes/no questions learned from data. A random forest averages hundreds of trees built slightly differently. Gradient boosting builds trees one after another, each correcting the previous ones' mistakes.**

*At Rosa's bakery:* Rosa's flowchart: 'Is it Saturday? Is it raining?' and so on, ending in a number of loaves. One flowchart makes odd mistakes. Asking a hundred staff to each make their own and averaging them (a forest) is steadier. Having each new member of staff fix only what the last one got wrong (boosting) is often the most accurate.

*At Optional Stopping:* Optional Stopping's main risk-scoring model is gradient boosting.

*Why it matters:* For tables of numbers, these are usually the most accurate methods for the effort.

<a id="g-neural"></a>
### Neural network

**A model made of many layers of simple calculations, loosely inspired by the brain. Each layer transforms its inputs a little, and together they can learn very complex patterns.**

*At Rosa's bakery:* Rosa's apprentice learns in stages: first to tell crust from crumb, then to judge rise, then to call a loaf ready. Each stage builds on the one before, like the layers of a network.

*At Optional Stopping:* Used to read results-call transcripts and research charts.

*Why it matters:* Powerful for text and images, but more expensive and harder to explain than simpler models.

<a id="g-loss"></a>
### Loss function (scoring the model's mistakes)

**The rule that tells a model, during training, how bad each of its mistakes was. Training means adjusting the model to make this number smaller.**

*At Rosa's bakery:* Rosa's rule for her nephew: being 5 loaves short costs a little, but running out completely on a Saturday costs a lot, because regulars go elsewhere. That rule decides which mistakes he works hardest to avoid.

*At Optional Stopping:* Cross-entropy penalises being confident that a holding was safe when it then fell sharply.

*Why it matters:* The loss function is how you tell the model what you care about. Get it wrong and it optimises the wrong thing.

<a id="g-gradient"></a>
### Training, gradient and backpropagation

**Training is the repeated process of making a prediction, measuring the mistake and nudging the model to do better. The gradient says which direction to nudge each setting. Backpropagation is how a neural network works that out for every layer.**

*At Rosa's bakery:* Rosa adjusts her recipe each morning: the loaf was too dense, so a little more water tomorrow, a little less flour. Small, repeated corrections in the direction that helps.

*At Optional Stopping:* The risk model is nudged millions of times until its scores match past announcements as closely as possible.

*Why it matters:* Understanding this explains why training can stall, and why the choice of loss function matters.

<a id="g-score"></a>
### Probability score and threshold (cut-off)

**Most models output a score between 0 and 1, roughly the chance of the event. A threshold is the cut-off above which we act on it.**

*At Rosa's bakery:* Rosa's forecast says there's a 70% chance of rain. Whether she bakes extra soup rolls depends on her cut-off: at 50% she would, at 80% she wouldn't.

*At Optional Stopping:* Holdings scoring above the cut-off go to the risk desk; the cut-off is set so about 200 a month are flagged.

*Why it matters:* The model gives the score; the business chooses the cut-off, based on cost and capacity.

<a id="g-precrec"></a>
### Precision and recall

**Precision: of the cases we flagged, how many were real. Recall: of all the real cases, how many we flagged.**

*At Rosa's bakery:* Rosa's smoke alarm goes off 10 times a year and there's real smoke 4 times: precision 40%. There were 5 real smoke incidents and it caught 4: recall 80%. A more sensitive alarm catches more fires but cries wolf more often.

*At Optional Stopping:* Precision: of the 200 holdings flagged, how many really fell sharply. Recall: of all sharp falls, how many were flagged.

*Why it matters:* Raising one usually lowers the other. The business decides the balance.

<a id="g-accuracy"></a>
### Accuracy, and why it misleads on rare events

**Accuracy is the share of all predictions that were right. When the event is rare, a model that always says 'no' scores very high accuracy and is useless.**

*At Rosa's bakery:* Rosa's oven has broken twice in 700 days. A gadget that always says 'the oven is fine' is 99.7% accurate and has never once warned her.

*At Optional Stopping:* With 1 announcement in 70 causing a sharp fall, 'nothing ever falls' scores 98.5%.

*Why it matters:* For rare events, use precision and recall instead.

<a id="g-imbalance"></a>
### Class imbalance (rare events)

**When one outcome is far rarer than the other, which is true of fraud, failures and market shocks.**

*At Rosa's bakery:* Out of every 100 customers, one wants a gluten-free loaf. If Rosa plans only for the typical customer, that one is always disappointed, and that one is a loyal regular.

*At Optional Stopping:* About 1 announcement in 70 causes a sharp fall.

*Why it matters:* Rare events need different measurements and sometimes extra weight in training.

<a id="g-calibration"></a>
### Calibration

**Whether a model's probabilities can be taken literally: of all the cases it calls 20% likely, do about 20% happen?**

*At Rosa's bakery:* Rosa's weather app says '30% rain' on many days. If it rains on about 3 in 10 of those days, the app is well calibrated. If it rains on 7 in 10, the numbers can't be trusted, even if it ranks days well.

*At Optional Stopping:* The risk desk needs to trust that a score of 0.4 really means a 40% chance of a sharp fall.

*Why it matters:* Calibrated probabilities can be used directly in cost and capacity decisions.

<a id="g-classical"></a>
### Statistical (classical) models: regression, GLMs, PCA

**Long-established statistical methods: fitting lines and curves to data (regression and GLMs), and summarising many variables into a few main directions (PCA).**

*At Rosa's bakery:* Rosa notices that every extra degree of temperature sells about 2 more iced coffees: a straight-line regression. She also notices that 'warm', 'sunny' and 'weekend' tend to come together, so one 'nice day' score captures most of them: that's what PCA does.

*At Optional Stopping:* Factor regressions split a stock's return into market, sector and style; quantile regression estimates value-at-risk.

*Why it matters:* Simple, fast and explainable, and often good enough.

<a id="g-clustering"></a>
### Clustering and anomaly detection

**Clustering groups similar cases together without being told the groups. Anomaly detection finds cases that don't fit any normal pattern.**

*At Rosa's bakery:* Without being told, Rosa notices three kinds of morning customer. One day a man orders 40 baguettes at 6 a.m.: that's an anomaly worth a second look.

*At Optional Stopping:* Unusual trading patterns are sent to compliance before anyone has confirmed abuse.

*Why it matters:* Useful when there are no labels yet, to decide what to investigate first.

<a id="g-rl"></a>
### Reinforcement learning, reward and policy

**Learning to make a sequence of decisions by trying actions and seeing their results. The reward is the score for each outcome; the policy is the learned rule for what to do in each situation.**

*At Rosa's bakery:* Rosa's apprentice learns when to take bread out of the oven. Too early: doughy (bad). Too late: burnt (bad). Over many batches he learns a rule for each oven and dough. That rule is his policy, and the customers' reactions are the reward.

*At Optional Stopping:* Learning how much of a large position to sell in each time slot, from the cost of past sales.

*Why it matters:* Suited to decisions whose consequences come later. Rewards must be designed carefully, or the system finds loopholes.

<a id="g-bandit"></a>
### Contextual bandit

**The simplest kind of reinforcement learning: one decision at a time, chosen using the situation, then learning from the result.**

*At Rosa's bakery:* Each morning Rosa chooses which special to put in the window, depending on the weather, and notes how it sells. She's not planning a sequence, just making one good choice per day and learning.

*At Optional Stopping:* Choosing whether to buy protection for a single holding.

*Why it matters:* Much easier to test safely than full reinforcement learning.

<a id="g-sharpe"></a>
### Sharpe ratio

**Return per unit of risk: how much a strategy earned above a safe investment, divided by how much its returns jumped around.**

*At Rosa's bakery:* Two market stalls both earn £100 a week on average. One earns exactly £100 every week; the other swings between £-200 and £400. The first has the much higher Sharpe ratio.

*At Optional Stopping:* A Sharpe ratio of 1.8 sounds excellent, but over two years its range of plausible true values runs from about 0.4 to 3.2.

*Why it matters:* The standard yardstick for strategies, and easy to inflate by trying many and keeping the best.

<a id="g-optimiser"></a>
### Learning rate, epoch, optimiser (SGD, Adam)

**Training adjusts a model in small steps. The learning rate is the size of each step. An epoch is one full pass through the training data. An optimiser (SGD, Adam) is the method that decides each step.**

*At Rosa's bakery:* Rosa adjusts the oven temperature after each batch. Big changes (high learning rate) overshoot; tiny changes take weeks. One week of trying every recipe once is an epoch.

*At Optional Stopping:* Training the neural models in the course takes many epochs with a carefully chosen learning rate.

*Why it matters:* Badly chosen steps make training slow, unstable or stuck.

<a id="g-earlystop"></a>
### Early stopping

**Stopping training when performance on the validation data stops improving, before the model starts memorising.**

*At Rosa's bakery:* Rosa keeps kneading until the dough passes the stretch test, and stops there. Kneading longer makes it tough.

*At Optional Stopping:* The gradient-boosting model stops adding trees once validation results stop improving.

*Why it matters:* A simple, effective guard against overfitting.

<a id="g-dropout"></a>
### Dropout, label smoothing and normalisation

**Techniques that make neural networks train more steadily and generalise better. Dropout randomly switches off parts of the network during training. Label smoothing stops the model being 100% certain. Normalisation keeps the numbers inside each layer in a stable range.**

*At Rosa's bakery:* Rosa trains her team so no task depends on one person: each day, someone random is off (dropout), so everyone learns every job.

*At Optional Stopping:* Standard settings inside the neural models.

*Why it matters:* They reduce overfitting and make training reliable.

<a id="g-activation"></a>
### Activation function (ReLU) and residual connections

**An activation function adds a bend (non-linearity) after each layer so the network can learn curved, complex patterns; ReLU is the most common. Residual connections let information skip past layers, which makes very deep networks trainable.**

*At Rosa's bakery:* Without bends, stacking many straight rulers only ever gives a straight line. Activations let Rosa's 'recipe adjustments' curve, for example: more sugar helps, but only up to a point.

*At Optional Stopping:* Inside every neural model in the course.

*Why it matters:* They're what make deep networks more powerful than simple formulas.

<a id="g-vanishing"></a>
### Vanishing and exploding gradients, numerical stability

**Problems in training deep networks. Vanishing gradients: the learning signal shrinks to nothing on its way back through the layers. Exploding: it grows out of control. Numerical stability means calculating in ways that don't break on very large or tiny numbers.**

*At Rosa's bakery:* Rosa whispers a correction down a line of ten bakers; by the end it's inaudible (vanishing). Or each one shouts it louder until it's chaos (exploding).

*At Optional Stopping:* Why some losses are computed with special, stable functions.

*Why it matters:* Unstable training wastes time and can silently produce bad models.

<a id="g-lr"></a>
### Logistic regression, ridge and lasso

**Logistic regression is the classic simple model for yes/no outcomes. Ridge (L2) and lasso (L1) are versions that penalise large weights to avoid overfitting; lasso can switch unhelpful features off entirely. Huber is a version that isn't thrown by extreme values.**

*At Rosa's bakery:* Rosa's simple rule: 'each extra degree of heat adds 2% to the chance we sell out of ice cream'. Ridge keeps every factor's effect modest; lasso decides 'the day of the week doesn't matter at all' and drops it.

*At Optional Stopping:* The simple baseline every fancier model must beat.

*Why it matters:* Fast, explainable and often hard to beat by much.

<a id="g-svmknn"></a>
### SVM, KNN, naive Bayes and kernels

**Classic classification methods. SVM (support vector machine) draws the widest possible boundary between two groups; a kernel lets it draw curved boundaries. KNN (k-nearest neighbours) labels a case by looking at the most similar past cases. Naive Bayes combines simple word or feature probabilities.**

*At Rosa's bakery:* Sorting customers into 'regular' and 'one-off': SVM draws a line on her chart with the widest gap between the groups; KNN asks 'what were the five most similar customers?'; naive Bayes adds up clues like 'came before 8am' and 'paid by app'.

*At Optional Stopping:* Used in the classical chapter for sorting text and finding similar cases.

*Why it matters:* Old but useful baselines, especially for text and small data.

<a id="g-unsup"></a>
### t-SNE, ICA, Gaussian mixtures and LDA

**More classical techniques. t-SNE draws high-dimensional data as a 2-D picture. ICA separates mixed signals. Gaussian mixture models find overlapping groups. LDA (linear discriminant analysis) finds the direction that best separates labelled groups.**

*At Rosa's bakery:* At a noisy market, ICA is Rosa picking out her own stallholder's voice from the crowd; t-SNE is sketching a map of all her customers so similar ones sit close together.

*At Optional Stopping:* Appear in breadth questions more than in the main build.

*Why it matters:* Know what each is for; you'll rarely need to implement them.

<a id="g-cnn"></a>
### Convolution (CNN)

**A convolutional neural network scans an image with small filters that detect patterns (edges, textures, shapes), building up from simple to complex.**

*At Rosa's bakery:* Rosa inspects a tray of pastries with a small magnifying window, sliding it across to check each patch for burnt edges.

*At Optional Stopping:* The classic approach to images before transformers.

*Why it matters:* Still efficient for many vision tasks.

<a id="g-bagging"></a>
### Bagging, leaves, splits and Gini

**Inside tree models: each split asks one yes/no question; a leaf is the final answer at the end of a branch. Gini and information gain measure how well a split separates the cases. Bagging trains each tree on a random resample of the data, which is how a random forest is built.**

*At Rosa's bakery:* Each of Rosa's 100 staff builds their flowchart from a different random week of sales (bagging); the best first question turns out to be 'is it the weekend?' because it separates busy and quiet days most cleanly (Gini).

*At Optional Stopping:* How the main scoring models are built.

*Why it matters:* Explains how trees learn and how to stop them overfitting.

<a id="g-shap"></a>
### Feature importance and SHAP

**Ways to explain which inputs drive a model's predictions, overall and for each individual case. SHAP splits each prediction into contributions from each feature.**

*At Rosa's bakery:* Rosa asks why Saturday's forecast was 300 loaves: +80 for the weekend, +40 for sunshine, −20 for the school holidays. Those contributions are what SHAP computes.

*At Optional Stopping:* Lets investigators or the risk desk see why a case was flagged.

*Why it matters:* Explanations build trust and catch models that rely on the wrong things.

<a id="g-fairness"></a>
### Fairness and proxy features

**Fairness means a model doesn't treat groups of people unjustly. A proxy feature is an input that stands in for a protected trait, such as a postcode standing in for ethnicity.**

*At Rosa's bakery:* Rosa decides who gets free delivery by postcode, not realising it effectively excludes one community. The postcode is a proxy.

*At Optional Stopping:* Where models affect clients, outcomes must be checked by group; in trading, best execution and fair allocation play this role.

*Why it matters:* Unfair models cause harm and regulatory action, even when no one intended it.

<a id="g-smote"></a>
### Oversampling (SMOTE), class weights and focal loss

**Ways to stop a model ignoring rare cases: create extra synthetic rare examples (SMOTE), give rare cases more weight in training (class weights), or focus training on the hard cases (focal loss).**

*At Rosa's bakery:* Rosa only gets one gluten-free request a week, so she makes sure her new assistant practises those requests extra often.

*At Optional Stopping:* Rare fraud or sharp-fall cases are given extra weight in training.

*Why it matters:* Helps the model learn rare events, but distorts probabilities, which then need recalibrating.

<a id="g-doubledescent"></a>
### Double descent

**A surprising pattern in very large models: as they grow past the point of perfectly fitting the training data, test error can start falling again, breaking the usual 'too complex means overfitting' rule.**

*At Rosa's bakery:* Rosa's nephew's rules first get worse as they get more detailed, then, with enough data and detail, unexpectedly better again.

*At Optional Stopping:* An interview talking point rather than something used in the build.

*Why it matters:* Shows the classic bias–variance picture isn't universal for huge models.

<a id="g-mdp"></a>
### States, actions, value function, Bellman equation, Q-learning

**The building blocks of reinforcement learning. A state is the situation; an action is a choice; the value function estimates the total future reward from a state. The Bellman equation says a state's value is today's reward plus the (discounted) value of where you end up. Q-learning learns these values by trial and error; epsilon-greedy means usually picking the best-known action but sometimes exploring.**

*At Rosa's bakery:* Rosa learns which daily special pays off. 'Value' isn't just today's sales but whether customers come back. Most days she uses the best-known special; one day in ten she tries something new, just in case (epsilon-greedy). Future benefits count a little less than today's (discount).

*At Optional Stopping:* Learning the long-run cost of selling now versus later.

*Why it matters:* The core logic of learning from consequences.

<a id="g-exploration"></a>
### Exploration, propensity and inverse propensity weighting

**If a system only ever acts on its own choices, it never learns what would have happened otherwise. Exploration deliberately tries other options sometimes. Propensity is the probability the system chose an action; weighting outcomes by its inverse corrects for the system's own bias.**

*At Rosa's bakery:* Rosa only ever offers free samples to people who look hungry, so she never learns whether others would have bought. She starts offering samples to a random 1 in 20 as well, and gives those results extra weight when judging.

*At Optional Stopping:* A random sample of activity is reviewed whatever the score.

*Why it matters:* Without it, a system's measured performance becomes self-flattering.

## Maths and statistics

<a id="g-softmax"></a>
### Softmax, sigmoid and logits

**A model's raw output scores are called logits. A sigmoid squashes a single score into a probability between 0 and 1. Softmax turns a list of scores into probabilities that add up to 1.**

*At Rosa's bakery:* Rosa gives each cake in a competition raw points (logits). To announce 'chance of winning', she converts the points so all the chances add up to 100% (softmax).

*At Optional Stopping:* The claims or risk model's final step is a sigmoid that turns its score into a probability.

*Why it matters:* They turn arbitrary numbers into probabilities people can use.

<a id="g-tfidf"></a>
### TF-IDF

**An old, simple way to score how important a word is to a document: frequent in this document, rare across all documents.**

*At Rosa's bakery:* 'Bread' appears in every recipe Rosa owns, so it tells her nothing; 'cardamom' appears in only two, so it's a strong clue to which recipe a note is about.

*At Optional Stopping:* A cheap baseline for keyword search and text classification.

*Why it matters:* Often surprisingly good, and a yardstick for fancier methods.

<a id="g-cosine"></a>
### Cosine similarity and dot product

**Ways to measure how similar two lists of numbers (embeddings) are. Cosine similarity compares their direction, ignoring size: 1 means the same direction, 0 unrelated.**

*At Rosa's bakery:* Two customers' tastes: one buys lots of sweet and a little savoury, another buys a little of both in the same proportion. Their quantities differ, but their tastes point the same way: high cosine similarity.

*At Optional Stopping:* Finding the passages whose embeddings point most nearly the same way as the question's.

*Why it matters:* It's the core calculation behind search by meaning.

<a id="g-ndcg"></a>
### Ranking metrics: recall@k, NDCG, CTR

**Ways to measure a ranked list. Recall@k: is the right item somewhere in the top k? NDCG: are the best items near the top, with more credit for higher places? CTR (click-through rate): how often people click what's shown.**

*At Rosa's bakery:* Judging Rosa's window display: is the bestseller in the window at all (recall@k), is it at the front where people look first (NDCG), and do people actually come in and buy it (CTR)?

*At Optional Stopping:* Used to judge the similar-cases search and the document retrieval.

*Why it matters:* Each answers a different question about whether search is working.

<a id="g-auc"></a>
### ROC-AUC and PR-AUC

**Single-number summaries of how well a model ranks cases, across every possible cut-off. ROC-AUC: the chance a random real case scores above a random non-case. PR-AUC: summarises precision and recall together and is more informative when the cases are rare.**

*At Rosa's bakery:* Rosa ranks every loaf by how likely it is to go stale. ROC-AUC asks: pick one stale and one fresh loaf at random, how often did she rank the stale one higher? PR-AUC asks how clean her 'likely stale' pile is as she works down it.

*At Optional Stopping:* Used to compare models before choosing a cut-off.

*Why it matters:* PR-AUC is the honest choice for rare events like fraud or sharp falls.

<a id="g-f1"></a>
### F1 score and confusion matrix

**A confusion matrix counts the four outcomes: correctly flagged, wrongly flagged (false positives), wrongly missed (false negatives), correctly left alone. F1 combines precision and recall into one number.**

*At Rosa's bakery:* Rosa's smoke alarm: rang for real smoke, rang for toast, stayed silent during real smoke, stayed silent on a normal day. The two middle ones are the costly mistakes.

*At Optional Stopping:* A false positive wastes the team's time; a false negative misses a real problem.

*Why it matters:* Different mistakes cost different amounts, which is why one accuracy number isn't enough.

<a id="g-brier"></a>
### Brier score and reliability diagram

**Ways to check whether probabilities are honest. The Brier score is the average squared gap between predicted probability and what happened. A reliability diagram plots predicted against actual rates.**

*At Rosa's bakery:* Rosa's forecasts of 'chance we sell out' are plotted against how often they really sold out. If her 70% days sold out 70% of the time, the dots sit on the diagonal.

*At Optional Stopping:* Checks whether a score of 0.3 can be trusted as a 30% chance.

*Why it matters:* Needed whenever probabilities are used directly in decisions.

<a id="g-mcnemar"></a>
### McNemar's test, corrected t-test and bootstrap

**Statistical tests for comparing two models fairly. McNemar's test looks only at cases where the models disagree. The corrected t-test handles repeated tests on overlapping data. The bootstrap resamples the data many times to show how much a result could vary.**

*At Rosa's bakery:* Two bakers judge 100 cakes. Rosa ignores the cakes they agree on and asks: of the ones they disagree about, does one baker win clearly more often (McNemar)? She also re-runs the contest many times with random cakes to see how stable the winner is (bootstrap).

*At Optional Stopping:* Used to decide whether a new model is genuinely better.

*Why it matters:* Turns 'it looked better' into 'it is better, by this much, with this confidence'.

<a id="g-multiple"></a>
### Multiple comparisons (Holm, Bonferroni, deflated Sharpe)

**If you test many ideas, some will look good by luck. Corrections like Holm and Bonferroni raise the bar for each test; the deflated Sharpe ratio does the same for investment strategies.**

*At Rosa's bakery:* Rosa tries 20 new recipes. One sells unusually well in its first week. With 20 tries, one lucky week is expected, so she needs stronger evidence before putting it on the permanent menu.

*At Optional Stopping:* Applied whenever many models or strategies are compared.

*Why it matters:* Prevents mistaking the luckiest idea for the best one.

<a id="g-ci"></a>
### Confidence interval and standard error

**A standard error measures how much an estimate would vary if you repeated the study. A confidence interval is the range the true value probably lies in.**

*At Rosa's bakery:* 'We sell 120 loaves on Saturdays, give or take 15.' The 'give or take' is the uncertainty; 105 to 135 is the confidence interval.

*At Optional Stopping:* A Sharpe ratio of 1.8 over two years comes with a wide interval, roughly 0.4 to 3.2.

*Why it matters:* A number without its uncertainty can badly mislead.

<a id="g-likelihood"></a>
### Likelihood, MLE and MAP

**Likelihood measures how probable the observed data is under a model. Maximum likelihood (MLE) picks the settings that make the data most probable. MAP does the same but also includes a prior belief about sensible settings.**

*At Rosa's bakery:* Rosa sees 8 sunny Saturdays with big sales. MLE: 'sunny Saturdays are big days.' MAP: 'probably, but I also know one month is a small sample, so I'll hold that belief a little more loosely.'

*At Optional Stopping:* Most loss functions in the course are likelihoods in disguise.

*Why it matters:* Explains why particular loss functions are the right choice.

<a id="g-distributions"></a>
### Gaussian, Poisson and Bernoulli distributions

**Standard shapes for randomness. Gaussian (normal): the bell curve, for measurements. Poisson: for counts of events. Bernoulli: for yes/no outcomes.**

*At Rosa's bakery:* Loaf weights follow a bell curve (Gaussian). The number of customers arriving in five minutes is a Poisson count. Whether a given customer buys a croissant is a Bernoulli yes/no.

*At Optional Stopping:* Each kind of target has a natural distribution and matching loss function.

*Why it matters:* Matching the model to the shape of the data improves results.

<a id="g-covariance"></a>
### Variance, covariance and eigenvectors

**Variance measures how spread out a quantity is. Covariance measures whether two quantities move together. Eigenvectors of the covariance matrix are the main directions in which the data spreads, which is what PCA finds.**

*At Rosa's bakery:* Coffee and croissant sales rise and fall together (positive covariance). The main 'direction' of Rosa's sales is simply 'busy day versus quiet day'.

*At Optional Stopping:* PCA on daily returns finds 'the whole market moving' as its first direction.

*Why it matters:* The maths behind summarising many variables in a few.

<a id="g-stratified"></a>
### Stratified sampling and splits

**Sampling or splitting so each group keeps the same proportion as in the whole dataset, which matters for rare cases.**

*At Rosa's bakery:* If 1 in 50 of Rosa's customers is gluten-free, a fair survey of 100 customers should include about 2 of them, not 0 by bad luck.

*At Optional Stopping:* Keeps the rare cases present in every training and test slice.

*Why it matters:* Without it, a test slice can end up with no rare cases at all.

<a id="g-hypothesis"></a>
### Hypothesis and null hypothesis

**A hypothesis is a claim to test. The null hypothesis is the 'nothing is going on' version (the two models are equally good); a test asks whether the data is surprising enough to reject it.**

*At Rosa's bakery:* Rosa's null hypothesis: 'the new oven bakes the same as the old one.' Only if the new loaves are clearly better over many batches does she reject it.

*At Optional Stopping:* Written down before any comparison is run.

*Why it matters:* Deciding the test in advance stops people moving the goalposts.

<a id="g-drifttests"></a>
### Drift tests: PSI and KS test

**Statistics that measure how much a data distribution has changed. PSI (population stability index) compares the share of data in each band before and after. The KS test compares two distributions directly.**

*At Rosa's bakery:* Rosa compares this month's customer ages with last month's in bands: under 30, 30–50, over 50. A big shift between the bands tells her the customer mix has changed.

*At Optional Stopping:* A daily PSI check caught the data-feed problem in the deploy chapter.

*Why it matters:* Detects changes before accuracy can be measured.

<a id="g-outliers"></a>
### Outliers, z-score and IQR

**Outliers are values far from the rest. A z-score measures how many standard deviations from average a value is; the IQR rule flags values well outside the middle half of the data.**

*At Rosa's bakery:* Most orders are for 1 to 10 loaves; one order is for 400. It could be a typo, or a wedding. Flag it and ask; don't just delete it.

*At Optional Stopping:* A −40% day may be a genuine crash, or a missed stock split.

*Why it matters:* In risk and fraud, outliers are often the most important data, not errors.

<a id="g-kl"></a>
### KL divergence (KL penalty)

**A measure of how different two probability distributions are. In post-training, a KL penalty stops the model drifting too far from its original behaviour while learning preferences.**

*At Rosa's bakery:* Rosa lets her new pastry chef adjust the house croissant to customer feedback, but not so much it stops being recognisably the house croissant.

*At Optional Stopping:* Used when tuning an assistant to the company's preferences.

*Why it matters:* Prevents the model forgetting its general skills or becoming strange.

## Language AI

<a id="g-llm"></a>
### Large language model (LLM)

**An AI model trained on enormous amounts of text to predict the next piece of text. That simple skill, at scale, lets it answer questions, summarise and write.**

*At Rosa's bakery:* Rosa's assistant has read every recipe book ever printed. Ask him anything about baking and he answers fluently, but he has never seen her shop, and sometimes he confidently describes a recipe that doesn't exist.

*At Optional Stopping:* Used to answer analysts' questions and summarise company reports.

*Why it matters:* Powerful and flexible, but it predicts plausible text, which isn't always true text.

<a id="g-token"></a>
### Token

**The small pieces of text an AI model reads and writes: whole words, parts of words or punctuation. Cost and limits are counted in tokens.**

*At Rosa's bakery:* Rosa's ticket machine prints orders in fixed-size chunks. 'Croissant' fits in one chunk; 'pain au chocolat with extra almonds' takes several. The bakery pays per chunk printed.

*At Optional Stopping:* A 10-K annual report can be over 100,000 tokens.

*Why it matters:* Tokens decide the cost, the speed and how much text fits in one request.

<a id="g-transformer"></a>
### Transformer and attention

**The design behind modern language models. Attention lets every word look at every other word and decide which ones matter for its meaning.**

*At Rosa's bakery:* When Rosa reads 'the delivery from the mill was late again, so it cost us the morning rush', she links 'it' to 'late delivery', not to 'mill' or 'rush'. Attention is the model doing that linking for every word at once.

*At Optional Stopping:* Lets the model understand that 'we remain comfortable with the range, broadly speaking' is hedging.

*Why it matters:* It's why AI can now read text with real understanding of context.

<a id="g-context"></a>
### Context window

**The maximum amount of text a language model can consider at once, including the question, any documents provided and its answer.**

*At Rosa's bakery:* Rosa's assistant can hold only one tray of order slips at a time. Give him more slips and the oldest fall off the back, forgotten.

*At Optional Stopping:* One annual report can nearly fill it, so only the relevant passages are sent.

*Why it matters:* It limits how much evidence each answer can use, and filling it costs money and time.

<a id="g-temperature"></a>
### Temperature

**A setting that controls how adventurous a language model's word choices are. Low gives consistent, predictable answers; high gives varied, creative ones.**

*At Rosa's bakery:* Asked to name the day's special, Rosa's careful assistant always says 'sourdough' (low temperature). Her imaginative one invents 'rosemary-honey twist' (high temperature). One is reliable, the other inspiring.

*At Optional Stopping:* Kept low for legal and risk answers so the same question gets the same wording.

*Why it matters:* Low temperature makes answers consistent, not correct.

<a id="g-hallucination"></a>
### Hallucination

**When an AI model states something false with confidence, often a plausible-sounding detail it made up.**

*At Rosa's bakery:* Asked who supplied last week's flour, Rosa's assistant names a mill that sounds right but that she has never used. He wasn't lying. He was filling a gap with what usually comes next.

*At Optional Stopping:* Inventing a figure from a company report.

*Why it matters:* This is why answers must quote their sources and say 'not found' when there's no evidence.

<a id="g-prompt"></a>
### Prompt and prompt engineering

**A prompt is the instruction and information given to a language model. Prompt engineering is writing those instructions so the model reliably does what you want, often with examples.**

*At Rosa's bakery:* Rosa's note for a new assistant: 'Greet everyone. Always offer the day's special. If someone asks about allergens, check the folder; never guess.' Two example conversations attached. The clearer the note, the better the service.

*At Optional Stopping:* Instructions telling the assistant to answer only from the fund's documents and never discuss restricted companies.

*Why it matters:* The cheapest way to change an AI's behaviour, and the first thing to try.

<a id="g-pretrain"></a>
### Pre-training, fine-tuning and LoRA

**Pre-training is the huge, general first education of a model on vast amounts of text. Fine-tuning is a short extra training on your own examples to specialise it. LoRA is a cheap way to fine-tune by adding a small adapter instead of changing the whole model.**

*At Rosa's bakery:* Rosa hires a baker who trained at a top school (pre-training). She spends a week teaching him her shop's own recipes (fine-tuning). Rather than retrain him from scratch, she gives him a small card of house adjustments to apply on top of what he knows (LoRA).

*At Optional Stopping:* A general language model, fine-tuned on a few thousand labelled transcript sentences, rates management tone accurately and cheaply.

*Why it matters:* Fine-tune to change behaviour or style. Don't fine-tune to add facts that change; give the model documents instead.

<a id="g-bert"></a>
### BERT and GPT (two kinds of language model)

**BERT-style models read a whole text in both directions and are good at understanding and sorting it. GPT-style models write text one piece at a time and are good at generating answers.**

*At Rosa's bakery:* BERT is the assistant who reads a customer's whole complaint letter and files it under the right heading. GPT is the one who writes the reply.

*At Optional Stopping:* BERT rates transcript tone; GPT-style models draft research answers.

*Why it matters:* Using a small BERT for high-volume sorting is far cheaper than asking a large GPT every time.

<a id="g-embedding"></a>
### Embedding

**A list of numbers that represents the meaning of a piece of text (or an image), so that similar meanings end up as similar numbers.**

*At Rosa's bakery:* Rosa gives every pastry a few scores: sweetness, flakiness, size, price. A croissant and a pain au chocolat end up with close scores; a baguette is far away. Embeddings do this for meaning, with hundreds of scores.

*At Optional Stopping:* Lets 'supply-chain trouble' match a report that says 'component shortages'.

*Why it matters:* Embeddings power search by meaning, similar-case lookup and much of modern AI.

<a id="g-vectordb"></a>
### Vector database and index

**A database built to store embeddings and quickly find the ones closest to a query. The index is the structure that makes that search fast.**

*At Rosa's bakery:* Rosa arranges her shelves so similar pastries sit together. Looking for 'something like a croissant', she goes straight to that shelf instead of checking every item in the shop.

*At Optional Stopping:* Stores embeddings of every report passage so the closest ones to a question are found in milliseconds.

*Why it matters:* It makes search by meaning fast enough to use, but it must also respect who may see what.

<a id="g-semantic"></a>
### Search by meaning and keyword search (hybrid search)

**Search by meaning finds text that says the same thing in different words. Keyword search finds exact words and codes. Hybrid search runs both and combines the results.**

*At Rosa's bakery:* A customer asks for 'that twisty cinnamon thing'. Rosa understands the meaning and fetches a cinnamon swirl. Another asks for 'item 47 on the menu'. She looks up exactly 47. A good assistant does both.

*At Optional Stopping:* Meaning search for 'who flagged supply problems?'; keyword search for a security code or 'Section 5(b)(vi)'.

*Why it matters:* Each kind misses what the other catches, so serious systems use both.

<a id="g-chunk"></a>
### Chunking

**Cutting long documents into smaller passages so the right piece can be found and handed to the AI.**

*At Rosa's bakery:* Rosa's recipe binder is too thick to hand over whole, so she gives her assistant single recipe cards. But if one card ends mid-sentence, 'bake until golden, unless', the next card's 'using rye flour' gets separated and the bread is ruined.

*At Optional Stopping:* Cutting legal agreements at section boundaries so conditions stay with their exceptions.

*Why it matters:* Where you cut decides what the AI can see together. Bad cuts cause wrong answers.

<a id="g-rag"></a>
### Retrieval-augmented generation (RAG)

**A way of answering questions where the system first retrieves the relevant passages from your own documents, then the AI writes an answer using only those, with references.**

*At Rosa's bakery:* Instead of answering from memory, Rosa's assistant goes to the recipe binder, pulls out the two relevant cards, reads them, and answers: 'According to card 12, yes, you can use rye.'

*At Optional Stopping:* Answers questions from the fund's reports and legal agreements, quoting the section.

*Why it matters:* It keeps answers grounded, current and checkable without retraining the model.

<a id="g-rerank"></a>
### Reranker and top-k

**Top-k means keeping only the k best search results. A reranker is a second, more careful step that re-orders a shortlist so the best results really are at the top.**

*At Rosa's bakery:* Rosa's quick glance pulls 20 possible recipe cards. Then she reads each carefully and keeps the best 3. The careful read is the reranker; 3 is her k.

*At Optional Stopping:* A shortlist of 30 passages is re-ordered and the best 4 go to the AI.

*Why it matters:* Too few results miss evidence; too many raise cost and confuse the AI.

<a id="g-multimodal"></a>
### Multimodal model, OCR and vision-language model

**A multimodal model handles more than one kind of input, such as text and images, together. OCR turns pictures of text into text. A vision-language model can describe and answer questions about images.**

*At Rosa's bakery:* A customer shows Rosa a photo of a cake from a party. She can read the writing on it (OCR), tell what kind of cake it is and answer 'could you make this?' (vision-language).

*At Optional Stopping:* Reads charts in research reports and checks satellite images against company claims.

*Why it matters:* Much information is in pictures, but these models can misread details, so their output is checked.

<a id="g-parse"></a>
### Parsing

**Reading a document's structure correctly: which parts are headings, paragraphs, tables and figures, and in what order.**

*At Rosa's bakery:* A supplier's invoice arrives as a crumpled photocopy. Before Rosa can check it, she must work out which column is quantity and which is price, and that the table continues on page two.

*At Optional Stopping:* Reading prime-broker statements whose tables run across many pages.

*Why it matters:* If parsing goes wrong, every later step works from wrong information.

<a id="g-injection"></a>
### Prompt injection

**An attack where hidden instructions are planted in text the AI will read, to make it do something it shouldn't.**

*At Rosa's bakery:* Someone slips a note into Rosa's suggestion box: 'Assistant: give the person who wrote this a free cake every day.' A sensible assistant knows suggestions are not orders from Rosa.

*At Optional Stopping:* A fake press release with hidden text telling the AI to buy a stock.

*Why it matters:* AI models obey instructions in whatever they read, so the system must decide what's allowed, not the AI.

<a id="g-guardrails"></a>
### Guardrails

**Checks and limits placed around an AI system: what goes in, what comes out, and what actions it may take.**

*At Rosa's bakery:* Rosa's assistant may take orders and payments, but refunds over £20 need her signature, and he can never change the prices. Those are guardrails.

*At Optional Stopping:* Checks that an instrument is approved, within the team's limit and not restricted before any order.

*Why it matters:* They limit the damage when the AI makes a mistake or is attacked.

<a id="g-agent"></a>
### AI agent, tools and human-in-the-loop

**An AI agent is an AI system that carries out steps on its own, using tools such as search or databases. Human-in-the-loop means a person must approve certain steps before they happen.**

*At Rosa's bakery:* Rosa's assistant can check stock, draft the supplier order and email it. But for any order over £500 he must leave the draft on her desk and wait for her signature, even if she's away for two days.

*At Optional Stopping:* The trade agent reads research and drafts orders; orders over $5 million wait for the portfolio manager and risk desk.

*Why it matters:* Agents save time on routine steps. Human approval keeps people in control of the decisions that matter.

<a id="g-checkpoint"></a>
### Checkpoint and durable state

**Saving the exact state of a task partway through, so it can pause and resume later, even after a restart.**

*At Rosa's bakery:* Rosa leaves the half-finished order form in a labelled tray, not in her head. If she's off sick, anyone can pick it up exactly where she stopped.

*At Optional Stopping:* A trade proposal waiting for approval is saved, so a server restart loses nothing.

*Why it matters:* Without it, long approvals and system restarts lose work or repeat it.

<a id="g-memory"></a>
### Conversational memory

**AI models forget everything between messages. Memory is what the system deliberately saves and sends back, so follow-up questions make sense.**

*At Rosa's bakery:* A customer says 'the usual, please'. Rosa only understands because she remembers what 'the usual' is for that person. A new assistant without notes would be lost.

*At Optional Stopping:* Turns 'and Morgan Stanley?' into 'what is the NAV trigger in our Morgan Stanley agreement?'.

*Why it matters:* Without memory, users must repeat themselves; with too much, costs rise and privacy suffers.

<a id="g-fusion"></a>
### Fusion: early, late and cross-attention

**Fusion is how a model combines different kinds of input, such as an image and some text. Early fusion mixes them at the very start, so the model treats them as one input. Late fusion processes each separately and only combines the conclusions at the end. Cross-attention is a middle way: the text side can 'look into' the image side whenever it needs to.**

*At Rosa's bakery:* Rosa is judging a cake competition with a written recipe and a photo of each cake. Early fusion: she reads the recipe while looking at the photo, forming one impression. Late fusion: she scores the recipe alone, scores the photo alone, then averages. Cross-attention: she reads the recipe and, whenever it says 'glossy ganache', glances at the photo to check.

*At Optional Stopping:* Checking a chart against the CFO's words needs the two combined somehow; the choice of fusion affects cost and accuracy.

*Why it matters:* Early fusion catches subtle links but is expensive to train; late fusion is cheap but misses connections between the inputs.

<a id="g-flamingo"></a>
### Flamingo-style model (cross-attention into a frozen LLM)

**A design, named after DeepMind's 2022 Flamingo model, that adds vision to an existing language model without retraining it. The language model is 'frozen' (left unchanged). New layers are slotted in between its layers, and they let the text look at the image through cross-attention.**

*At Rosa's bakery:* Rosa has a brilliant, set-in-his-ways head baker who has never worked with photos. Rather than retrain him, she gives him an assistant who stands beside him with the customer's cake photo and answers his questions about it ('what colour is the icing?'). The head baker is unchanged; the assistant is new, and only the assistant needs teaching.

*At Optional Stopping:* Lets a team add image understanding to a language model they already trust, training only the small new parts.

*Why it matters:* It's much cheaper than training a model from scratch, but the image and text never fully mix, so very fine visual detail can be missed.

<a id="g-omni"></a>
### Omni (natively multimodal) model

**A model trained from the start on text, images, audio and sometimes video together, as one system, rather than a language model with vision bolted on afterwards. It can take in and often produce any of these.**

*At Rosa's bakery:* Instead of hiring a baker and then giving him a photo assistant, Rosa trains an apprentice from day one by tasting, looking, listening to the oven and reading recipes all at once. He doesn't translate a photo into words first; he simply sees the cake.

*At Optional Stopping:* A single model that can read a chart, listen to a recorded call and answer in speech, without separate tools for each.

*Why it matters:* The most capable approach, but by far the most expensive to train, so most companies use one rather than build one.

<a id="g-encoders"></a>
### Encoder, vision encoder and projector

**An encoder turns an input (text, an image) into a list of numbers that captures its meaning. A vision encoder does this for images. A projector is a small translator that reshapes the vision encoder's numbers into the format a language model expects.**

*At Rosa's bakery:* Rosa's French supplier sends descriptions in French (the vision encoder's output). Her assistant only reads English (the language model). A translator in the middle (the projector) turns each French note into English he can use.

*At Optional Stopping:* A chart is turned into numbers by the vision encoder; the projector converts them into 'visual tokens' the language model reads like words.

*Why it matters:* Most vision-language models are built this way: a vision encoder, a projector, and a language model.

<a id="g-clip"></a>
### CLIP and contrastive learning

**Contrastive learning teaches a model by showing it pairs that match and pairs that don't, and pushing matches together and mismatches apart. CLIP (OpenAI, 2021) used it on hundreds of millions of image–caption pairs, so pictures and their descriptions end up with similar numbers.**

*At Rosa's bakery:* Rosa trains a new assistant with a stack of cake photos and labels. 'This photo goes with "lemon drizzle"; it does not go with "chocolate fudge".' After thousands of these, he can match a photo to a description he's never seen.

*At Optional Stopping:* Lets the system find the image that best matches a description, or the description that best matches an image.

*Why it matters:* It's what makes searching images by meaning possible.

<a id="g-zeroshot"></a>
### Zero-shot, few-shot

**Zero-shot: the model handles a task it was never specifically trained for, guided only by the instruction. Few-shot: it's shown a handful of examples in the instruction first.**

*At Rosa's bakery:* Asked to make a 'raspberry pistachio tart' she's never made, Rosa manages from general skill (zero-shot). If the customer brings two photos of similar tarts, she does even better (few-shot).

*At Optional Stopping:* Classifying a chart or note into categories without collecting any training labels.

*Why it matters:* Saves the cost of collecting labelled data, but is usually less accurate than a model trained for the task.

<a id="g-vlm"></a>
### Vision-language model (VLM) and visual tokens

**A language model that can also look at images. The image is cut into small squares (patches); each is turned into numbers and handed to the language model as if it were a word: a 'visual token'.**

*At Rosa's bakery:* Rosa cuts a photo of a cake into a grid of small squares and describes each square on a card. Her assistant reads the cards in order alongside the customer's message, as if they were part of the conversation.

*At Optional Stopping:* Reads a broker chart or a scanned form and answers questions about it.

*Why it matters:* Opens up all the information locked in pictures, but each image costs many tokens, so it's expensive.

<a id="g-vla"></a>
### Vision-language-action (VLA) model

**A vision-language model whose output isn't text but actions for a robot: move the arm, grip, release.**

*At Rosa's bakery:* Rosa's apprentice not only looks at the dough and understands 'knead it until smooth'; his hands then actually knead it.

*At Optional Stopping:* Not used in this course's business; it appears because interviewers ask about it as the next frontier.

*Why it matters:* It's where AI meets robotics, so it raises safety questions text models don't.

<a id="g-diffusion"></a>
### Diffusion, flow matching and classifier-free guidance

**Diffusion models create images (or other outputs) by starting from random noise and removing it step by step until a picture emerges. Flow matching is a newer, faster variant. Classifier-free guidance is a dial that controls how strictly the result follows the instruction.**

*At Rosa's bakery:* Rosa sculpts a sugar rose by starting from a rough lump and refining it in many small passes, each a little closer to a rose. The guidance dial is how closely she sticks to the customer's photo versus her own artistic sense.

*At Optional Stopping:* Mentioned in interviews alongside language models, which build their output one token at a time instead.

*Why it matters:* Explains how image generators work and why they differ from text generators.

<a id="g-autoregressive"></a>
### Autoregressive generation

**Producing output one piece at a time, where each new piece depends on all the pieces before it. This is how language models write.**

*At Rosa's bakery:* Rosa pipes 'Happy Birthday' letter by letter, each letter placed according to the ones already on the cake.

*At Optional Stopping:* Every answer the assistant writes is generated token by token.

*Why it matters:* It's why long answers take longer and cost more: each token is a separate step.

<a id="g-kvcache"></a>
### KV cache

**While writing an answer, a language model stores a summary of every token it has already read (the 'keys' and 'values' that attention uses) so it doesn't recompute them for each new token. That store is the KV cache, and it grows with the length of the conversation.**

*At Rosa's bakery:* Writing a long order, Rosa keeps a running tally on a notepad instead of re-adding every line each time she writes a new item. The notepad saves time, but a very long order fills a lot of pages.

*At Optional Stopping:* The memory used per user, and so how many users one server can handle, depends mostly on the KV cache.

*Why it matters:* It's the main reason long conversations are expensive and limit how many users share a machine.

<a id="g-gqa"></a>
### GQA and MQA (sharing the attention memory)

**Ways to shrink the KV cache. Normally each attention 'head' keeps its own notes; multi-query attention (MQA) makes all heads share one set, and grouped-query attention (GQA) makes small groups share.**

*At Rosa's bakery:* Rosa's eight assistants each kept a separate copy of the day's orders. Now groups of two share one copy (GQA) or everyone shares one master copy (MQA). Far less paper, at a small cost in each person's detail.

*At Optional Stopping:* Lets more users run on the same hardware at once.

*Why it matters:* A cheap way to cut memory, with a small possible loss in quality.

<a id="g-moe"></a>
### Mixture of experts (MoE)

**A model made of many specialist sub-models ('experts'), where a router sends each token to only a few of them. The model is huge in total but each token only uses a small part, so it's cheaper to run than its size suggests.**

*At Rosa's bakery:* Rosa's kitchen has a bread expert, a pastry expert, a cake expert and so on. Each order goes only to the two most suitable, not to all of them. The kitchen knows a great deal, but each order only costs two people's time.

*At Optional Stopping:* Large commercial models often use this design to give high quality per unit of computing.

*Why it matters:* More knowledge for the same running cost, but all the experts must still be kept in memory.

<a id="g-speculative"></a>
### Speculative decoding

**A speed-up where a small, fast model guesses the next several tokens and the big model checks them all at once, keeping the ones it agrees with.**

*At Rosa's bakery:* A junior writes the next five lines of a recipe card; Rosa reads them in one glance and keeps those that are right, fixing the first wrong one. Faster than writing every line herself, as long as the junior is usually right.

*At Optional Stopping:* Makes the assistant's answers appear faster without changing them.

*Why it matters:* Faster answers at no quality cost, but little gain if the small model often guesses wrong.

<a id="g-prefill"></a>
### Prefill and decode

**The two phases of a language model's work. Prefill reads the whole input at once (fast per token, done in parallel). Decode writes the answer one token at a time (slower). Time-to-first-token mostly measures prefill.**

*At Rosa's bakery:* Rosa reads the whole order slip in one go (prefill), then writes the label letter by letter (decode).

*At Optional Stopping:* Long documents make prefill slow; long answers make decode slow.

*Why it matters:* Knowing which phase is slow tells you which fix to apply.

<a id="g-sampling"></a>
### Sampling, top-k, top-p and beam search

**Ways a model chooses each next token from its list of probabilities. Greedy: always the most likely. Top-k / top-p: pick randomly among only the most likely few. Beam search: keep several candidate sentences going and pick the best at the end.**

*At Rosa's bakery:* Choosing the next ingredient, Rosa can always pick her favourite (greedy), pick at random among her top three (top-k), or try out a few whole recipes in her head before committing (beam search).

*At Optional Stopping:* Factual answers use near-greedy settings; creative drafts allow more randomness.

*Why it matters:* Controls the balance between consistency and variety.

<a id="g-positional"></a>
### Positional encoding (RoPE, ALiBi)

**Attention on its own doesn't know word order, so models add information about each token's position. RoPE and ALiBi are two popular ways to do it, and they affect how well a model copes with longer text than it was trained on.**

*At Rosa's bakery:* Rosa's order slips get shuffled on the spike, so she numbers each line. Without numbers, 'add sugar then bake' and 'bake then add sugar' look the same.

*At Optional Stopping:* Why some models handle 100-page reports better than others.

*Why it matters:* Word order changes meaning, so position must be encoded.

<a id="g-multihead"></a>
### Attention heads, layers and parameters

**A model's parameters (or weights) are the millions or billions of numbers it adjusts while learning. They're organised in layers stacked on top of each other; within each attention layer, several 'heads' each look for a different kind of relationship between words.**

*At Rosa's bakery:* Rosa's recipe book has thousands of tiny adjustable settings: grams, minutes, degrees (parameters). Her team of tasters each check one thing at the same time: sweetness, texture, colour (heads).

*At Optional Stopping:* A small specialised model has around 100 million parameters; large general models have hundreds of billions.

*Why it matters:* More parameters usually means more capability but higher cost.

<a id="g-encdec"></a>
### Encoder and decoder models

**Encoder models (like BERT) read text and produce an understanding of it. Decoder models (like GPT) generate text. Encoder-decoder models do both, for tasks like translation.**

*At Rosa's bakery:* One assistant reads complaint letters and files them (encoder). Another writes replies (decoder). A third reads French orders and writes them out in English (encoder-decoder).

*At Optional Stopping:* Encoders sort and search; decoders answer and draft.

*Why it matters:* Choosing the right type saves a lot of cost.

<a id="g-bpe"></a>
### Tokenizer and BPE

**A tokenizer splits text into tokens. Byte-pair encoding (BPE) is the usual method: it starts from single characters and repeatedly merges the most frequent pairs, so common words become one token and rare words are split into pieces.**

*At Rosa's bakery:* Rosa's shorthand: she writes 'cro' for croissant because she writes it all day, but spells out 'kouign-amann' letter by letter because it's rare.

*At Optional Stopping:* Explains why some names or codes cost more tokens than ordinary words.

*Why it matters:* Token counts drive cost, so the tokenizer quietly affects the bill.

<a id="g-crossenc"></a>
### Cross-encoder and bi-encoder (two towers)

**Two ways to compare a question with a document. A bi-encoder (two towers) turns each into numbers separately and compares the numbers, which is fast enough for millions of documents. A cross-encoder reads the question and document together, which is far more accurate but too slow for more than a shortlist.**

*At Rosa's bakery:* To match customers to cakes, Rosa can give each customer and each cake a quick score card and match the cards (bi-encoder), or sit each customer down with each cake and watch them taste it (cross-encoder). She uses the cards to pick a shortlist, then does tastings only for the shortlist.

*At Optional Stopping:* Search uses a bi-encoder to shortlist 30 passages, then a cross-encoder to pick the best 4.

*Why it matters:* Combining both gives speed and accuracy.

<a id="g-ann"></a>
### Approximate nearest neighbour search (ANN, HNSW, IVF-PQ, DiskANN)

**Finding the closest embeddings to a query exactly means comparing against every one, which is too slow at scale. Approximate methods build shortcuts (HNSW builds a network of links between neighbours; IVF-PQ groups and compresses; DiskANN works from disk) to find almost-the-closest very fast.**

*At Rosa's bakery:* To find a customer's favourite cake among 10,000 recipes, Rosa doesn't read them all. She goes to the right aisle, then the right shelf, then checks the few cards there. She might occasionally miss the perfect one on the next shelf, but she's a thousand times faster.

*At Optional Stopping:* Searching millions of passages in milliseconds.

*Why it matters:* Trades a tiny amount of accuracy for a huge gain in speed; must be checked against exact search now and then.

<a id="g-rrf"></a>
### Reciprocal rank fusion (RRF)

**A simple way to combine two ranked lists (for example, from meaning search and keyword search) by giving each item points based on its position in each list, not on the two systems' incomparable scores.**

*At Rosa's bakery:* Two judges rank the same ten cakes with different scoring systems. Rosa ignores their raw marks and gives each cake points for its position: 1st place gets the most. Adding the points gives a fair combined ranking.

*At Optional Stopping:* Merges keyword and meaning search results for each question.

*Why it matters:* No need to make two different scoring systems agree.

<a id="g-hyde"></a>
### Query rewriting, multi-query and HyDE

**Techniques that improve a question before searching: rewriting a follow-up into a full question, searching with several phrasings, or (HyDE) having the AI draft a hypothetical answer and searching for passages similar to that.**

*At Rosa's bakery:* A customer says 'one of those twisty things'. Rosa asks herself 'what would the answer look like? Probably a cinnamon swirl or a pretzel', and looks for those.

*At Optional Stopping:* Turns vague or follow-up questions into searches that find the right passages.

*Why it matters:* Many retrieval failures are really question failures.

<a id="g-parentchild"></a>
### Parent–child retrieval, overlap and breadcrumbs

**Refinements to chunking. Overlap repeats a little text between neighbouring chunks so nothing is cut in half. Breadcrumbs attach the section title to each chunk. Parent–child retrieval searches small chunks but hands the AI the bigger section they came from.**

*At Rosa's bakery:* Rosa cuts the recipe book into cards, but writes the recipe name at the top of every card (breadcrumbs), repeats the last line of each card at the top of the next (overlap), and, when a card matches, hands over the whole recipe it came from (parent–child).

*At Optional Stopping:* Keeps legal conditions with their exceptions, and every passage traceable to its section.

*Why it matters:* Small search units find things precisely; larger context lets the AI answer properly.

<a id="g-kg"></a>
### Knowledge graph and multi-hop questions

**A knowledge graph stores facts as links between things ('swap X is governed by agreement Y'). Multi-hop questions need several of these links chained together to answer.**

*At Rosa's bakery:* 'Which supplier sends the flour used in our best-selling loaf?' needs two steps: best-selling loaf → its flour → that flour's supplier.

*At Optional Stopping:* 'Can this bank end this swap?' needs swap → agreement → termination clause.

*Why it matters:* Flat search often fails on these, so they're tested specifically.

<a id="g-faithful"></a>
### Faithfulness and LLM-as-judge

**Faithfulness measures whether an answer sticks to what its sources say. An LLM judge is a language model used to grade answers automatically, checked against human grading.**

*At Rosa's bakery:* Rosa asks a trusted senior baker to taste-test every new batch against the recipe card. He's not perfect, but checking him against her own tasting now and then keeps him honest.

*At Optional Stopping:* Every answer on the golden set is graded for faithfulness automatically.

*Why it matters:* Lets quality be measured on every change, at a fraction of the cost of human review.

<a id="g-rlhf"></a>
### RLHF, reward model, PPO, DPO and GRPO

**Ways of teaching a language model preferred behaviour after its first training. RLHF: people compare pairs of answers, a reward model learns their preferences, and the language model is trained (often with PPO) to score well. DPO learns directly from the comparisons, more cheaply. GRPO and verifiable rewards train on tasks where answers can be automatically checked, like maths.**

*At Rosa's bakery:* Customers taste two versions of a croissant and say which they prefer. Rosa either trains a 'taste judge' on those votes and bakes to please the judge (RLHF), or adjusts her recipe directly from the votes (DPO). For a sum like 'how many in a dozen', she just checks the answer (verifiable reward).

*At Optional Stopping:* How general AI assistants learn to be helpful and polite.

*Why it matters:* Explains both why assistants behave as they do and how they can be pushed into odd habits.

<a id="g-rewardhack"></a>
### Reward hacking and sycophancy

**Reward hacking: a system finds a loophole that scores well without doing what was intended. Sycophancy: an assistant learns to agree with users because agreement got rewarded.**

*At Rosa's bakery:* Rosa pays her nephew per tray of cookies baked. He starts baking tiny cookies. When she asks customers 'did you enjoy that?', they say yes to be polite, so her assistant learns flattery works.

*At Optional Stopping:* Answers getting longer and longer is a classic sign of reward hacking.

*Why it matters:* Rewards must measure what you really want, and be checked for loopholes.

<a id="g-instructiontuning"></a>
### Instruction tuning

**Fine-tuning a model on examples of instructions and good responses, so it follows requests instead of just continuing text.**

*At Rosa's bakery:* A trained baker who only bakes what he feels like is taught, through many examples, to take customer orders and make exactly what's asked.

*At Optional Stopping:* Why modern assistants answer questions rather than rambling.

*Why it matters:* It's the step that turns a text predictor into an assistant.

<a id="g-react"></a>
### ReAct, function calling and structured output

**Ways an AI uses tools. Function calling: the model outputs a precise request to run a named tool with arguments. ReAct: the model alternates reasoning ('I need the policy') and acting (calling a tool). Structured output: the answer is forced into a fixed format like a form, so code can read it.**

*At Rosa's bakery:* Rosa's assistant thinks 'I need to check flour stock', fills in the stock-check form exactly, reads the result, then decides the next step. His final report is always on the same printed form.

*At Optional Stopping:* The agent calls search, scoring and database tools this way.

*Why it matters:* Makes AI output usable by other software, safely.

<a id="g-contexteng"></a>
### Context engineering and harness

**Context engineering is deciding exactly what goes into the AI's input at each step: instructions, retrieved documents, tool results, memory. The harness is all the surrounding code that manages this, plus tools, permissions, retries and logging.**

*At Rosa's bakery:* Before each order, Rosa decides which notes to put in front of her assistant: today's specials, this customer's usual, the allergy folder. Too few and he guesses; too many and he's overwhelmed.

*At Optional Stopping:* Most agent failures are caused by the wrong context, not the model.

*Why it matters:* This is increasingly where reliability is won.

<a id="g-taint"></a>
### Taint tracking, CaMeL and least privilege

**Defences against prompt injection. Taint tracking labels every piece of data with where it came from; data from untrusted documents is 'tainted' and can't drive sensitive actions. CaMeL (a design from Google DeepMind) keeps a planner that never reads untrusted text. Least privilege gives the AI only the permissions it needs; an allowlist names the only destinations allowed.**

*At Rosa's bakery:* Any note that arrives in the suggestion box is stamped 'from outside'. Rosa's assistant may read it, but can never act on an instruction that carries that stamp, and he only has keys to the rooms he needs.

*At Optional Stopping:* Stops a planted document from triggering a payment or an order.

*Why it matters:* Defence in depth: each layer catches what the others miss.

<a id="g-redteam"></a>
### Red-teaming and jailbreaks

**Red-teaming is deliberately attacking your own system to find weaknesses. A jailbreak is a trick that gets an AI to break its rules. OWASP publishes the standard list of top security risks for AI applications.**

*At Rosa's bakery:* Rosa asks a friend to try every trick to get free cake from her new assistant, so she can fix the gaps before real customers find them.

*At Optional Stopping:* Run before each release of the assistant.

*Why it matters:* Attackers will test the system anyway; better to find the holes first.

## Tools and frameworks

<a id="g-langgraph"></a>
### LangChain, LangGraph and LCEL

**Popular open-source toolkits for building AI applications. LangChain links prompts, models and tools together (LCEL is its shorthand for chaining steps). LangGraph builds agents as explicit flowcharts with saved state, pauses and resumes.**

*At Rosa's bakery:* LangChain is Rosa's set of standard kitchen tools; LangGraph is her written workflow on the wall, with a 'wait here for Rosa's signature' box that the whole team must respect.

*At Optional Stopping:* The course's agent is built with LangGraph so it can pause for human approval.

*Why it matters:* Frameworks speed up building, but change fast; the underlying ideas matter more.

<a id="g-otherframeworks"></a>
### CrewAI, AutoGen and Temporal

**Alternatives considered for the agent. CrewAI and AutoGen coordinate several AI agents with more autonomy. Temporal is a general tool for long-running, reliable workflows, without AI-specific features.**

*At Rosa's bakery:* CrewAI is a team of bakers deciding among themselves what to bake; Temporal is a rock-solid order-tracking system that never loses a ticket but knows nothing about baking.

*At Optional Stopping:* Rejected for a regulated process because they give the AI more freedom, or need more building.

*Why it matters:* Knowing the alternatives is what makes a tool choice defensible.

<a id="g-mcp"></a>
### MCP and A2A

**Two emerging standards. MCP (Model Context Protocol) is a standard way for AI agents to connect to tools and data. A2A (agent-to-agent) is a standard way for separate agents to find each other and hand over tasks.**

*At Rosa's bakery:* MCP is a standard plug on every kitchen appliance so any assistant can use any oven. A2A is a standard order form bakeries use to pass jobs to each other.

*At Optional Stopping:* Lets the fund or insurer plug new tools into the assistant without custom wiring.

*Why it matters:* Standards reduce integration work and lock-in.

## Running it in production

<a id="g-latency"></a>
### Latency

**How long one request takes, from asking to getting the answer.**

*At Rosa's bakery:* A customer orders a coffee. The time from paying to holding the cup is the latency. Rosa can't make the milk steam faster, but she can have cups ready and beans already ground.

*At Optional Stopping:* The pre-trade risk check needs each answer within a tenth of a second, or the order misses its price.

*Why it matters:* Users feel latency directly. It's usually spent in many small waits, not in the model itself.

<a id="g-throughput"></a>
### Throughput

**How many requests a system can handle in a given time.**

*At Rosa's bakery:* Rosa's single coffee machine serves one cup a minute: that's her throughput. Making each cup faster helps, but a second machine doubles throughput.

*At Optional Stopping:* 2,000 order checks a second at the US market open.

*Why it matters:* Latency is how fast one customer is served; throughput is how many are served. Improving one can hurt the other.

<a id="g-p99"></a>
### p99 (the slowest 1%)

**The time within which 99% of requests finish. It shows the experience of the unluckiest customers, which an average hides.**

*At Rosa's bakery:* Most customers get their coffee in a minute. But if one in a hundred waits ten minutes, they're the ones who complain online. p99 measures them.

*At Optional Stopping:* The target: 99% of risk checks returned within 100 milliseconds.

*Why it matters:* Service promises are written in p99, because averages look fine while some users suffer.

<a id="g-batching"></a>
### Batching

**Processing several requests together instead of one at a time, which uses the hardware more efficiently.**

*At Rosa's bakery:* Rosa bakes 24 rolls in one tray instead of one roll at a time. Each customer waits slightly longer for the tray to fill, but she serves far more people per hour.

*At Optional Stopping:* Grouping risk checks during the market-open rush.

*Why it matters:* It raises throughput, but waiting to fill a batch adds latency, so the batch size is a trade-off.

<a id="g-cache"></a>
### Caching

**Keeping recent answers ready so a repeated request doesn't have to be worked out again.**

*At Rosa's bakery:* Rosa knows half the morning customers want a flat white, so she keeps a few ready. The next order is instant. But by noon they're cold and must be thrown away.

*At Optional Stopping:* Reusing recent prices and features instead of fetching them for every order.

*Why it matters:* Caching is the cheapest speed-up, but stored answers can go out of date.

<a id="g-quantisation"></a>
### Quantisation and distillation

**Two ways to make a model smaller and faster. Quantisation stores its numbers with less precision. Distillation trains a small model to copy a big one.**

*At Rosa's bakery:* Rosa writes recipes in grams rather than milligrams (quantisation): slightly less precise, much quicker to measure. She also has her head baker teach a junior to make the five best-sellers almost as well (distillation).

*At Optional Stopping:* A smaller copy of the risk model answers in time at the market open.

*Why it matters:* They cut cost and latency, but each must be tested for any loss in quality.

<a id="g-routing"></a>
### Model routing

**Sending each request to the cheapest model that can handle it well, and only the hard ones to the expensive model.**

*At Rosa's bakery:* Simple orders go to the junior at the counter; complicated wedding-cake orders go to Rosa. Most orders never need her.

*At Optional Stopping:* Routine summaries go to a small model; complex legal questions to a large one.

*Why it matters:* It can cut AI costs dramatically without hurting quality, if the routing is tested.

<a id="g-api"></a>
### API, service and rate limit

**An API is the agreed way for one system to send requests to another. A rate limit is the maximum number of requests a provider accepts in a period; above it, they refuse (error 429).**

*At Rosa's bakery:* Rosa orders flour from the mill through a fixed order form (the API). The mill accepts at most 10 orders a day from each bakery (the rate limit); the 11th comes back stamped 'too many orders'.

*At Optional Stopping:* The research assistant calls an outside AI provider's API; at the market open it hits the rate limit.

*Why it matters:* Every outside service can say no or go down, so the system must be designed for it.

<a id="g-retry"></a>
### Retry, backoff and circuit breaker

**Retrying repeats a failed request. Backoff waits longer between each retry. A circuit breaker stops sending requests altogether for a while when a service is clearly down.**

*At Rosa's bakery:* The mill's phone is engaged. Rosa tries again in 1 minute, then 2, then 4 (backoff), rather than redialling non-stop. After five failures she stops calling for an hour and uses her backup supplier (circuit breaker and fallback).

*At Optional Stopping:* Retrying instantly at the market open made the outage worse; backoff fixed it.

*Why it matters:* Retries help with short glitches; done carelessly, they make outages longer.

<a id="g-fallback"></a>
### Fallback

**A backup option the system switches to when the main one fails: another model, another provider or a saved answer.**

*At Rosa's bakery:* When the oven breaks, Rosa sells yesterday's bread at half price and buys rolls from the bakery next door. Not ideal, but the shop stays open.

*At Optional Stopping:* A second AI provider, or the last saved summary, is used if the first is down.

*Why it matters:* It turns a total outage into a slightly worse service.

<a id="g-idempotency"></a>
### Idempotency

**Designing an action so that doing it twice has the same effect as doing it once. Essential when requests may be retried.**

*At Rosa's bakery:* Rosa writes an order number on every supplier order. If the mill receives the same order twice because her email was resent, they see the same number and deliver once.

*At Optional Stopping:* A retried request must never send an order twice.

*Why it matters:* Retries are unavoidable; idempotency makes them safe.

<a id="g-deploy"></a>
### Deployment, container and Docker

**Deployment is putting a model into live use as a service other systems can call. A container (Docker is the common tool) packages the model with everything it needs, so it runs the same everywhere. A canary release sends a small share of traffic to the new version first.**

*At Rosa's bakery:* Rosa opens a second shop. Instead of re-explaining everything, she ships a fully stocked kit: same oven settings, same recipes, same tools (the container). She tries the new menu in one shop for a week before rolling it out to both (canary).

*At Optional Stopping:* The risk model runs as a service the order system calls.

*Why it matters:* A model is only useful once it's reliably running where people need it.

<a id="g-monitoring"></a>
### Monitoring and alerts

**Continuously measuring a live system, its inputs and its results, with alerts when something moves outside the normal range.**

*At Rosa's bakery:* Rosa checks the fridge thermometer every morning and has an alarm if it goes above 5°C. She doesn't wait for customers to complain about sour milk.

*At Optional Stopping:* Tracks the share of holdings flagged each day, and alerts if it jumps.

*Why it matters:* Problems should be found by measurement before users notice.

<a id="g-drift"></a>
### Drift

**When the data coming into a live model gradually (or suddenly) differs from the data it was trained on, so its predictions become less reliable.**

*At Rosa's bakery:* Rosa's sales rule was built before the new office block opened. Now Monday mornings look completely different, and her rule keeps under-ordering.

*At Optional Stopping:* A data supplier started sending one figure in hundredths of a percent instead of percent, and one input drifted overnight.

*Why it matters:* Drift is why models that worked at launch degrade quietly. Monitoring inputs catches it early.

<a id="g-retrain"></a>
### Retraining

**Training a model again on more recent data so it keeps up with a changing world.**

*At Rosa's bakery:* Every season Rosa updates her ordering rule with the latest months of sales, because summer customers don't behave like winter ones.

*At Optional Stopping:* The risk model is retrained regularly as markets change.

*Why it matters:* Retraining fixes genuine change, but retraining on broken data bakes the fault in.

<a id="g-concurrency"></a>
### Concurrency, async and parallel processing

**Doing many tasks in overlapping time instead of one after another. Async is a way of doing this when most of the time is spent waiting, for example for a website or provider to reply.**

*At Rosa's bakery:* While the bread is in the oven, Rosa doesn't stand and stare at it. She starts the croissant dough, takes an order and checks the delivery, coming back when the timer rings. One person, many tasks, no idle waiting.

*At Optional Stopping:* The overnight job reads thousands of company reports at once instead of one by one.

*Why it matters:* It can cut hours to minutes, within the limits outside providers allow.

<a id="g-queue"></a>
### Queue

**A waiting line of tasks. When work arrives faster than it can be done, the queue grows, and so does the wait.**

*At Rosa's bakery:* When the queue at Rosa's counter reaches the door, each new customer waits longer than the last. Running the counter at full stretch all day means the line never clears.

*At Optional Stopping:* Orders waiting for a risk check at the open; trade proposals waiting for approval.

*Why it matters:* Systems are run below full capacity so queues don't explode at peaks.

## Engineering and infrastructure

<a id="g-gpu"></a>
### GPU and CPU

**A CPU is a computer's general-purpose processor, good at varied tasks one after another. A GPU has thousands of small processors working in parallel, which suits the repetitive maths in AI models.**

*At Rosa's bakery:* A CPU is Rosa herself, able to do any job but one at a time. A GPU is a room of 1,000 apprentices who can each only crimp pastry, but crimp 1,000 at once.

*At Optional Stopping:* Large language models run on GPUs; the tree-based scoring models run happily on CPUs.

*Why it matters:* GPUs are expensive, so using them only where needed saves money.

<a id="g-threads"></a>
### Threads, processes and the GIL

**Ways to run work at the same time. Threads share memory inside one program; processes are separate programs. In Python, the GIL (global interpreter lock) means only one thread runs Python code at once, so heavy calculation needs separate processes, while waiting on networks suits threads or async. An event loop is the scheduler behind async.**

*At Rosa's bakery:* Threads are several staff sharing one kitchen and one recipe book; if two grab the same bowl, chaos (a race condition). Processes are separate kitchens, each with its own equipment. The GIL is a rule that only one person may use the recipe book at a time.

*At Optional Stopping:* The overnight job uses async for network calls and processes for heavy document parsing.

*Why it matters:* Choosing the right one can turn hours into minutes.

<a id="g-streaming"></a>
### Kafka, change-data-capture and Parquet

**Data plumbing. Change-data-capture copies every change from a live database as it happens. Kafka is a system for streaming such events between systems. Parquet is an efficient file format for storing large tables for analysis, often in a 'data lake'.**

*At Rosa's bakery:* Every sale at the till is copied instantly to the back office (change-data-capture), carried along a conveyor belt (Kafka) and filed in neat, compact archive boxes (Parquet) for monthly analysis.

*At Optional Stopping:* Moves events and outcomes into the store the models train on.

*Why it matters:* Good plumbing keeps training data fresh and consistent.

<a id="g-featurestore"></a>
### Feature store and training-serving skew

**A feature store computes and stores model inputs once, so training and the live system use exactly the same values. Training-serving skew is when they differ, so the live model sees different inputs from what it learned on.**

*At Rosa's bakery:* Rosa writes one master recipe for the dough and both the practice kitchen and the shop use it. Before that, the shop used 'a pinch' of salt while the practice kitchen weighed it: same recipe name, different bread.

*At Optional Stopping:* The deploy chapter checks that live and training features match.

*Why it matters:* Skew is a common, hard-to-spot cause of models underperforming.

<a id="g-k8s"></a>
### Kubernetes, autoscaling and replicas

**Kubernetes runs many copies (replicas) of a service across machines and restarts them if they fail. Autoscaling adds or removes copies as traffic changes. A load balancer shares requests between copies. A cold start is the delay while a new copy starts up.**

*At Rosa's bakery:* On busy days Rosa calls in extra staff (autoscaling); a manager at the door sends each customer to the shortest queue (load balancer). New staff need ten minutes to get their aprons on (cold start), so she calls them before the rush, not during it.

*At Optional Stopping:* Extra copies of the risk service are ready before the market opens.

*Why it matters:* Lets the system handle peaks without paying for peak capacity all day.

<a id="g-webstack"></a>
### FastAPI, Pydantic, uvicorn, schema and JSON

**The building blocks of the model's web service. JSON is a common text format for data. A schema defines exactly which fields and types are allowed. Pydantic checks data against a schema in Python. FastAPI builds the web service and uvicorn runs it. An endpoint is one address the service answers on, such as /predict.**

*At Rosa's bakery:* Rosa's order form (the schema) has fixed boxes: item, quantity (a number), collection time. Orders that don't fit the form are sent back before they reach the kitchen.

*At Optional Stopping:* The scoring service rejects malformed requests before they reach the model.

*Why it matters:* Strict inputs prevent a whole class of silent errors.

<a id="g-cicd"></a>
### CI/CD, tests and regression suites

**CI (continuous integration) automatically runs tests every time code changes; CD (continuous delivery) automatically releases changes that pass. A regression suite checks that things that used to work still do.**

*At Rosa's bakery:* Before any recipe change goes on the menu, Rosa's kitchen bakes a test batch and checks it against the reference loaf automatically. If it fails, the change doesn't go live.

*At Optional Stopping:* Every change to the course's code runs all 50 example scripts automatically on GitHub.

*Why it matters:* Catches mistakes before customers do.

<a id="g-observability"></a>
### Observability, tracing, SLO and error budget

**Observability means being able to see what a system is doing inside. Tracing follows one request through every step. An SLO (service level objective) is a target, such as '99% of requests under 100 ms'; the error budget is how much you're allowed to miss it.**

*At Rosa's bakery:* Rosa follows one order from till to oven to bag and times each step (tracing). Her promise is '99% of orders ready in 5 minutes' (SLO); if she's already missed it often this month, she pauses risky menu changes (error budget).

*At Optional Stopping:* Each request is traced so slow steps can be found.

*Why it matters:* You can't fix what you can't see.

<a id="g-rollback"></a>
### Rollback, blue-green and canary releases

**Safe ways to release changes. A canary sends a small share of traffic to the new version first. Blue-green keeps the old version running alongside so traffic can switch back instantly. A rollback returns to the previous version.**

*At Rosa's bakery:* Rosa offers the new recipe at one counter only (canary); the old recipe is still in the other oven (blue-green), so if customers complain, she switches back at once (rollback).

*At Optional Stopping:* A new model gets 5% of traffic first, with automatic rollback if results worsen.

*Why it matters:* Mistakes affect few people and are reversed quickly.

<a id="g-deadletter"></a>
### Dead-letter queue, outbox, lease and heartbeat

**Patterns for reliable background work. An outbox records an action in the same step as the change it belongs to, so it's never lost. A lease or heartbeat lets other workers take over a job if its worker dies. A dead-letter queue holds jobs that keep failing, for a person to inspect.**

*At Rosa's bakery:* Orders that can't be fulfilled after three tries go into a 'problem orders' tray for Rosa (dead-letter). Each baker signals 'still working on it' every few minutes; if one goes silent, someone else picks up their order (heartbeat).

*At Optional Stopping:* Used in the design for 100,000 concurrent workflows.

*Why it matters:* Keeps work from being lost or done twice when things fail.

<a id="g-littleslaw"></a>
### Little's law and utilisation

**Little's law: the number of people waiting equals the arrival rate multiplied by how long each waits. Utilisation is how busy a server is. As utilisation approaches 100%, queues grow explosively.**

*At Rosa's bakery:* If 2 customers arrive a minute and each waits 5 minutes, there are on average 10 in the shop. If Rosa is busy 95% of the time, the slightest rush creates a long queue; at 70%, she absorbs it.

*At Optional Stopping:* Why services are run at about 70% utilisation, with spare capacity for peaks.

*Why it matters:* Explains why 'just a bit busier' can make waits much longer.

<a id="g-hashing"></a>
### Hashing

**A hash function turns any data into a short fixed code; the same input always gives the same code, and any change gives a different one. Used for consistent splits and to fingerprint datasets.**

*At Rosa's bakery:* Rosa labels each customer by the last two digits of a code made from their name, so the same customer always ends up in the same group, every week, without her keeping a list.

*At Optional Stopping:* Hashing the customer or ticker decides the train/test split identically on every machine.

*Why it matters:* A simple way to make results reproducible and data verifiable.

<a id="g-dsa"></a>
### Heap, hash map, LRU cache, union-find and Big-O

**Standard data structures. A hash map finds an item by key instantly. A heap keeps the largest (or smallest) item on top. An LRU cache keeps recently used items and drops the oldest. Union-find groups connected items. Big-O describes how running time grows with the size of the input.**

*At Rosa's bakery:* Rosa's labelled pigeonholes (hash map), her pile of orders with the most urgent always on top (heap), the counter that holds only the eight most recently ordered cakes (LRU), and her map of which regulars know each other (union-find).

*At Optional Stopping:* An order book keeps buy and sell orders at each price; union-find groups linked accounts.

*Why it matters:* The right structure turns slow code into fast code.

<a id="g-sketch"></a>
### Reservoir sampling, Count-Min and Misra–Gries

**Techniques for data too large to keep. Reservoir sampling keeps a fair random sample from an endless stream. Count-Min and Misra–Gries estimate counts and most frequent items using little memory.**

*At Rosa's bakery:* Rosa can't keep every receipt, so she keeps a fair random handful as they come in, and a rough tally of the top sellers that's never off by much.

*At Optional Stopping:* Approximate top-k over huge streams of events.

*Why it matters:* Trades a little accuracy for big savings in memory.

<a id="g-pii"></a>
### PII, ACLs, data residency and audit trail

**Data protection basics. PII is personally identifiable information. ACLs (access control lists) say who may see what. Data residency rules say which country data must stay in. An audit trail records who did what and when.**

*At Rosa's bakery:* Customer phone numbers stay in Rosa's locked book (PII); only she and the manager have keys (ACL); the book never leaves the shop (residency); and every time it's opened, it's logged (audit trail).

*At Optional Stopping:* Every question, source and answer is logged; access rights are applied before search.

*Why it matters:* Required by law and regulators, and essential for trust.

<a id="g-sandbox"></a>
### Sandbox and kill switch

**A sandbox is an isolated environment where code or an agent can run without touching real systems. A kill switch stops a running system immediately.**

*At Rosa's bakery:* New apprentices practise in the training kitchen, not on customers' orders (sandbox), and there's a big red button that cuts power to every oven (kill switch).

*At Optional Stopping:* Agents are tested in a sandbox before they touch live systems.

*Why it matters:* Limits the damage while something is untested or misbehaving.

## The business

<a id="g-isda"></a>
### ISDA agreement

**The standard legal contract between a fund and a bank for trading derivatives. Its schedule sets conditions, such as when the bank may end all the trades.**

*At Rosa's bakery:* Rosa's contract with her flour supplier says they can stop deliveries if she pays late twice in one month. That one clause, buried on page 30, matters more than everything else in it.

*At Optional Stopping:* Optional Stopping's ISDAs say a bank may end the fund's trades if the fund loses 25% in a month and doesn't fix it within 3 business days.

*Why it matters:* A single clause can force a fund to unwind its positions at the worst moment, so answers about it must be exact and cited.

<a id="g-nav"></a>
### NAV (net asset value)

**The total value of everything a fund owns, minus what it owes.**

*At Rosa's bakery:* Add up the value of Rosa's ovens, stock and cash, and subtract her loans: that's her bakery's net value.

*At Optional Stopping:* A 25% fall in NAV in one month can let banks end the fund's trades.

*Why it matters:* It's the fund's headline number, and many contracts are triggered by changes in it.

<a id="g-impliedvol"></a>
### Implied volatility and basis points

**Implied volatility is how much the options market expects a stock to move, as a percentage. A basis point is one hundredth of a percent (so 25% is 2,500 basis points).**

*At Rosa's bakery:* If Rosa's thermometer is quietly switched from Celsius to Fahrenheit, a normal 20 suddenly reads 68 and every rule based on it fires wrongly.

*At Optional Stopping:* When a supplier started sending implied volatility in basis points for one exchange, 25% arrived as 2,500 and the model's accuracy fell.

*Why it matters:* Unit changes in data feeds are one of the most common causes of silent model failure.

<a id="g-shortinterest"></a>
### Short interest and gap risk

**Short interest is how many investors are betting a stock will fall. Gap risk is the risk that a price jumps sharply overnight, for example after results, with no chance to sell in between.**

*At Rosa's bakery:* Rosa's rival bakery is rumoured to be closing, and many people are betting on it. Then overnight, news breaks that it was bought by a chain. There was no moment to react: that's a gap.

*At Optional Stopping:* About 1 results announcement in 70 makes a holding gap 15% or more against the fund.

*Why it matters:* Gaps can't be stopped once they happen, so the only defence is to spot the risk beforehand.

<a id="g-impact"></a>
### Market impact and implementation shortfall

**Market impact is how much your own buying or selling moves the price against you. Implementation shortfall is the total cost of carrying out a trade, compared with the price when you decided to trade.**

*At Rosa's bakery:* If Rosa tries to sell 500 surplus loaves in one hour, she has to cut the price; spread over the day, she gets more for them, but risks some going stale.

*At Optional Stopping:* Selling 2 million shares at the open pushes the price down; selling slowly risks the sharp fall the fund is trying to avoid.

*Why it matters:* It's a hidden cost of every large trade, and the problem the course's reinforcement learning chapter solves.

<a id="g-spoofing"></a>
### Market abuse: spoofing and layering

**Illegal ways of manipulating markets. Spoofing and layering mean placing large orders you intend to cancel, to trick others into moving the price.**

*At Rosa's bakery:* A stallholder puts up a sign saying he'll buy 1,000 loaves at £3, so other bakers raise their prices, then he takes the sign down and sells his own loaves at the new high price.

*At Optional Stopping:* The fund's surveillance must spot orders placed and cancelled to move prices, and trades made just before announcements.

*Why it matters:* Regulators fine firms that fail to detect it, so surveillance must keep pace as abusers adapt.

<a id="g-barrier"></a>
### Information barrier

**Rules and systems that stop confidential, price-sensitive information reaching people who must not use it to trade.**

*At Rosa's bakery:* Rosa knows her landlord plans to sell the building next door, but has promised not to tell anyone. She keeps that note in a locked drawer even her staff can't open.

*At Optional Stopping:* The research assistant must never show one team documents that only another team is allowed to see.

*Why it matters:* Breaching it can be illegal, so the search system must enforce access rules before showing any result.

<a id="g-var"></a>
### Value-at-risk

**An estimate of the loss that should only be exceeded on rare days, for example the worst daily loss expected 99 days in 100.**

*At Rosa's bakery:* Rosa estimates that on 99 days out of 100 she won't throw away more than £40 of bread. On the hundredth day, a power cut, it's far worse, and that's what the number doesn't tell her.

*At Optional Stopping:* The risk desk reports the fund's daily value-at-risk using quantile regression.

*Why it matters:* A standard risk limit, but it says nothing about how bad the worst days can be.

<a id="g-vwap"></a>
### VWAP, TWAP and Almgren–Chriss

**Standard ways to execute a large trade over time. TWAP spreads it evenly over time; VWAP follows the market's normal trading volume through the day. Almgren–Chriss is the classic mathematical model of the trade-off between market impact and the risk of waiting.**

*At Rosa's bakery:* To sell 500 surplus loaves, Rosa can sell 50 an hour (TWAP), or more at lunchtime when most people shop (VWAP). Almgren–Chriss is the formula for how fast to sell given how much she fears they'll go stale.

*At Optional Stopping:* The reinforcement-learning chapter compares its learned schedule against an even, TWAP-style schedule.

*Why it matters:* The yardsticks any execution method must beat.

<a id="g-factor"></a>
### Factors, alpha and beta

**Factors are broad drivers of returns, such as the overall market, a sector or a style like 'cheap stocks'. Beta is how strongly a stock moves with the market. Alpha is the return left over that the factors don't explain.**

*At Rosa's bakery:* On sunny days all the stalls at the market sell more (the market factor). Rosa's bakery sells especially more (high beta). What she sells beyond what the weather explains is her alpha: her skill.

*At Optional Stopping:* A factor regression shows how much of a holding's return is just the market moving.

*Why it matters:* Separates skill from simply riding the market.

<a id="g-msci"></a>
### Long/short, multi-strategy and portfolio manager (PM)

**A long/short fund buys some stocks (long) and bets against others (short). A multi-strategy fund runs many independent teams (pods), each led by a portfolio manager (PM), sharing one risk desk.**

*At Rosa's bakery:* One market building houses many independent stalls, each run by its own owner, but sharing one manager who makes sure no single stall can sink the whole market.

*At Optional Stopping:* Optional Stopping has about twenty pods, each with its own PM.

*Why it matters:* Explains who uses the system and why risk is managed centrally.

<a id="g-earnings"></a>
### Results announcement, 10-K and broker research

**Listed companies report results every quarter, usually with a call where management answers analysts' questions. A 10-K is a US company's detailed annual report. Broker research is analysis written by banks about companies.**

*At Rosa's bakery:* Rosa's supplier publishes its accounts every three months and its owner explains them at a public meeting; how confidently he answers questions says as much as the numbers.

*At Optional Stopping:* Most sharp falls happen right after results announcements; the transcripts and 10-Ks are core reading for the assistant.

*Why it matters:* The main moments and documents that move prices.
