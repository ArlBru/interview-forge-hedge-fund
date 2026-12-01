# The words, explained

Every technical term in the course, in plain English. Each entry has a story within the story: Rosa's corner bakery, a small business with the same problems as a large AI system.

[A/B test and shadow mode](#g-abtest) · [Accuracy, and why it misleads on rare events](#g-accuracy) · [AI agent, tools and human-in-the-loop](#g-agent) · [API, service and rate limit](#g-api) · [Back-test](#g-backtest) · [Batching](#g-batching) · [BERT and GPT (two kinds of language model)](#g-bert) · [Bias and variance](#g-biasvar) · [Caching](#g-cache) · [Calibration](#g-calibration) · [Checkpoint and durable state](#g-checkpoint) · [Chunking](#g-chunk) · [Class imbalance (rare events)](#g-imbalance) · [Classification and regression](#g-classreg) · [Clustering and anomaly detection](#g-clustering) · [Concurrency, async and parallel processing](#g-concurrency) · [Context window](#g-context) · [Contextual bandit](#g-bandit) · [Conversational memory](#g-memory) · [Cross-validation](#g-crossval) · [Data leakage](#g-leakage) · [Dataset and snapshot](#g-dataset) · [Decision trees, random forests and gradient boosting](#g-trees) · [Deployment, container and Docker](#g-deploy) · [Drift](#g-drift) · [Embedding](#g-embedding) · [Fallback](#g-fallback) · [Feature](#g-feature) · [Golden set (evaluation set)](#g-golden) · [Guardrails](#g-guardrails) · [Hallucination](#g-hallucination) · [Idempotency](#g-idempotency) · [Implied volatility and basis points](#g-impliedvol) · [Information barrier](#g-barrier) · [ISDA agreement](#g-isda) · [Label (outcome)](#g-label) · [Large language model (LLM)](#g-llm) · [Latency](#g-latency) · [Look-ahead bias](#g-lookahead) · [Loss function (scoring the model's mistakes)](#g-loss) · [Machine learning, AI and deep learning](#g-ml) · [Market abuse: spoofing and layering](#g-spoofing) · [Market impact and implementation shortfall](#g-impact) · [Model routing](#g-routing) · [Monitoring and alerts](#g-monitoring) · [Multimodal model, OCR and vision-language model](#g-multimodal) · [NAV (net asset value)](#g-nav) · [Neural network](#g-neural) · [Overfitting (memorising)](#g-overfitting) · [p99 (the slowest 1%)](#g-p99) · [Parsing](#g-parse) · [Pre-training, fine-tuning and LoRA](#g-pretrain) · [Precision and recall](#g-precrec) · [Probability score and threshold (cut-off)](#g-score) · [Prompt and prompt engineering](#g-prompt) · [Prompt injection](#g-injection) · [Quantisation and distillation](#g-quantisation) · [Queue](#g-queue) · [Regularisation](#g-regularisation) · [Reinforcement learning, reward and policy](#g-rl) · [Reranker and top-k](#g-rerank) · [Retraining](#g-retrain) · [Retrieval-augmented generation (RAG)](#g-rag) · [Retry, backoff and circuit breaker](#g-retry) · [Search by meaning and keyword search (hybrid search)](#g-semantic) · [Sharpe ratio](#g-sharpe) · [Short interest and gap risk](#g-shortinterest) · [Statistical (classical) models: regression, GLMs, PCA](#g-classical) · [Statistical significance and p-value](#g-significance) · [Supervised and unsupervised learning](#g-supervised) · [Survivorship bias](#g-survivorship) · [Temperature](#g-temperature) · [Throughput](#g-throughput) · [Token](#g-token) · [Training, gradient and backpropagation](#g-gradient) · [Training, validation and test data](#g-split) · [Transformer and attention](#g-transformer) · [Value-at-risk](#g-var) · [Vector database and index](#g-vectordb)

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
