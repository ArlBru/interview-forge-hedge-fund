# One muse per chapter (hedge-fund edition): original chalk-style SVG art + a story from history, philosophy, literature or art.
def svg(label, body):
    return f'<svg viewBox="0 0 320 210" class="art" role="img" aria-label="{label}">{body}</svg>'

def T(x, y, s, c="w", size=17, anchor="start"):
    return f'<text x="{x}" y="{y}" class="t{c}" font-size="{size}" text-anchor="{anchor}">{s}</text>'

import math
MUSES = {}
MUSES["foundations"] = ("Pascal, Fermat and the unfinished game", svg("Two letters crossing between Paris and Toulouse above a tree of future coin tosses",
 '<rect class="w" x="22" y="30" width="70" height="46" rx="3"/><path class="w" d="M22 30 L57 56 L92 30"/>'
 '<rect class="w" x="228" y="30" width="70" height="46" rx="3"/><path class="w" d="M228 30 L263 56 L298 30"/>'
 '<path class="a" d="M96 46 C140 24 180 24 224 46" stroke-dasharray="5 6"/><path class="c" d="M224 64 C180 86 140 86 96 64" stroke-dasharray="5 6"/>'
 '<circle class="w" cx="160" cy="112" r="6"/>'
 '<line class="a" x1="160" y1="118" x2="110" y2="146"/><line class="c" x1="160" y1="118" x2="210" y2="146"/>'
 + ''.join(f'<line class="{c}" x1="{x}" y1="152" x2="{x+d}" y2="180"/>' for x,d,c in [(110,-26,"a"),(110,26,"c"),(210,-26,"a"),(210,26,"c")])
 + ''.join(f'<circle class="dot" cx="{x}" cy="{y}" r="3.5"/>' for x,y in [(110,148),(210,148),(84,184),(136,184),(184,184),(236,184)])
 + T(57, 96, "Pascal", "a", 18, "middle") + T(263, 96, "Fermat", "c", 18, "middle") + T(160, 18, "1654: how do we split the stakes?", "w", 16, "middle")),
 "In 1654 a gambler asked Blaise Pascal how to split the pot fairly when a game of chance is stopped before anyone has won. Pascal wrote to Pierre de Fermat, and the letters that went back and forth between Paris and Toulouse founded probability theory. The best part: they solved the same problem two different ways. Fermat listed every possible future of the game and counted. Pascal reasoned backwards from the end, one round at a time, with expected values.",
 "That's the prelude's lesson. One business problem, several families of method, and the data decides which fits. The fund's gap-risk question is supervised learning, its unlabelled oddities are anomaly detection, its transcripts need deep learning, and its decisions about when to sell are Pascal's backward induction, which we now call dynamic programming and reinforcement learning.")

MUSES["pipeline"] = ("Wald and the bullet-holed bombers", svg("Outline of a bomber with bullet holes on the wings and fuselage but none on the engines",
 '<path class="w" d="M160 40 L170 70 L172 150 L160 178 L148 150 L150 70 Z"/>'
 '<path class="w" d="M150 92 L40 116 L40 128 L150 116"/><path class="w" d="M170 92 L280 116 L280 128 L170 116"/>'
 '<path class="w" d="M152 160 L118 172 L152 168"/><path class="w" d="M168 160 L202 172 L168 168"/>'
 '<ellipse class="m" cx="100" cy="114" rx="11" ry="8"/><ellipse class="m" cx="220" cy="114" rx="11" ry="8"/>'
 + ''.join(f'<circle class="dot" cx="{x}" cy="{y}" r="2.6"/>' for x,y in [(60,120),(72,118),(128,110),(136,114),(250,120),(262,122),(188,112),(196,110),(160,82),(158,132),(164,140),(156,100)])
 + T(100, 96, "no holes here?", "m", 16, "middle") + T(220, 96, "armour here", "m", 16, "middle")
 + T(160, 202, "you only see the planes that came home", "a", 16, "middle")),
 "During the Second World War, the US military counted bullet holes on bombers returning from missions and proposed adding armour where the holes clustered: wings and fuselage. The statistician Abraham Wald pointed out that they were looking only at the planes that came back. Planes hit in the engines didn't return to be counted. The armour belonged where the holes <em>weren't</em>.",
 "A price database that only contains today's listed companies is the returning bombers. The firms that went bust, were delisted or were taken over have quietly vanished, so every backtest looks braver and safer than reality. A point-in-time pipeline keeps the planes that didn't come home: the full historical universe, with fundamentals as they were first reported, not as they were later restated.")

MUSES["bias"] = ("Clever Hans, the horse who could count", svg("A horse tapping a hoof in front of a blackboard, with a man's raised eyebrow in the corner",
 '<path class="w" d="M70 160 L74 110 Q76 86 100 82 L150 80 Q172 80 176 100 L180 160"/>'
 '<path class="w" d="M150 80 Q160 52 186 44 L206 50 Q212 62 198 66 L182 70"/>'
 '<line class="w" x1="84" y1="160" x2="84" y2="186"/><line class="w" x1="100" y1="160" x2="100" y2="186"/><line class="w" x1="164" y1="160" x2="164" y2="186"/><line class="a" x1="178" y1="160" x2="190" y2="182"/>'
 '<path class="a" d="M196 190 q6 -6 12 0 M212 190 q6 -6 12 0" opacity=".7"/>'
 '<rect class="c" x="228" y="40" width="78" height="56" rx="3"/>'
 + T(267, 76, "3 + 2 = ?", "c", 19, "middle")
 + '<path class="m" d="M248 140 q14 -10 28 0"/><circle class="m" cx="256" cy="152" r="3"/><circle class="m" cx="270" cy="152" r="3"/>'
 + T(262, 182, "the real signal", "m", 16, "middle") + T(110, 30, "tap tap tap tap tap", "a", 17, "middle")),
 "In 1900s Berlin, a horse called Clever Hans appeared to do arithmetic, tapping out answers with his hoof. Experts were convinced. Then the psychologist Oskar Pfungst noticed that Hans only got it right when the questioner knew the answer and Hans could see them. The horse was reading tiny changes in posture and face as the count approached the answer. He had learned a cue, not arithmetic.",
 "Our first gap-risk tree was a Clever Hans. It scored 99.6% because it had found cues that happened to line up with last year's gaps, tickers and dates, not the fragility behind them. Pfungst's method is still the test: take away the cue (a new period, unseen companies) and see whether the horse can still count. In finance this failure has its own name, backtest overfitting.")

MUSES["loss"] = ("Dostoevsky's gambler and the price of certainty", svg("A roulette wheel beside the curve minus log p rising steeply as confidence in the truth falls",
 '<circle class="w" cx="78" cy="110" r="56"/><circle class="w" cx="78" cy="110" r="34"/><circle class="a" cx="78" cy="110" r="6"/>'
 + ''.join(f'<line class="w" x1="{78+34*__import__("math").cos(t*0.5236):.1f}" y1="{110+34*__import__("math").sin(t*0.5236):.1f}" x2="{78+56*__import__("math").cos(t*0.5236):.1f}" y2="{110+56*__import__("math").sin(t*0.5236):.1f}" opacity=".6"/>' for t in range(12))
 + T(78, 192, "zero! zero!", "a", 18, "middle")
 + '<line class="w" x1="170" y1="176" x2="306" y2="176"/><line class="w" x1="170" y1="176" x2="170" y2="36"/>'
 '<path class="m" d="M178 40 C184 110 200 150 230 164 S290 174 304 175"/>'
 + T(300, 196, "p(truth) → 1", "w", 15, "end") + T(180, 30, "−log p", "m", 18) + T(238, 120, "certain and wrong", "m", 15)),
 "In Dostoevsky's novella <em>The Gambler</em> (1866), written in a rush to pay his own gambling debts, the formidable grandmother arrives at the Roulettenburg casino and puts everything on zero. When zero comes up she is certain the system works, and bets again, and again, ever more confidently, until the fortune is gone. Dostoevsky knew the feeling: the ruin doesn't come from the bets you were unsure of. It comes from the ones you were sure of.",
 "Cross-entropy charges exactly for that. Its penalty, minus log of the probability you gave the truth, is small when you were unsure and wrong, and grows without limit as you become certain and wrong. A gap-risk model that put 1% on a name that then gapped 20% has made the grandmother's bet. Cross-entropy's gradient makes that the biggest lesson in the batch, and MSE's barely notices it.")

MUSES["classical"] = ("Galton's quincunx and regression to the mean", svg("A board of pegs with balls falling into a bell-shaped pile of bins",
 ''.join(f'<circle class="dot" cx="{160+(c-r/2)*22:.0f}" cy="{36+r*14}" r="2.6"/>' for r in range(7) for c in range(r+1))
 + '<path class="a" d="M150 20 L160 30 L170 20"/>'
 + ''.join(f'<rect class="c" x="{72+i*22}" y="{184-h}" width="18" height="{h}" rx="2"/>' for i,h in enumerate([6,18,40,58,40,18,6,2][:8]))
 + '<path class="m" d="M60 182 C110 182 130 120 160 120 S210 182 262 182" stroke-dasharray="4 5"/>'
 + T(36, 70, "tall parents", "w", 15) + T(36, 88, "→ less tall", "w", 15) + T(36, 106, "children", "w", 15)
 + T(286, 140, "the mean", "m", 15, "end")),
 "Francis Galton built a board of pegs, the quincunx, and dropped balls through it: each bounce random, the pile at the bottom always the same bell shape. In 1886 he noticed something stranger in families. Very tall parents tended to have children who were tall, but less so. Very short parents had children closer to average too. He called it \"regression towards mediocrity\". That's where the word regression comes from.",
 "Every PM meets Galton. The pod with the best year usually does worse the next, and the stock with the most extreme quarter usually calms down. Some of that is skill fading, much of it is just regression to the mean. A factor regression separates the two: how much of a return was the market, the sector and the style, and how much was left over. PCA on the fund's daily returns finds the first factor without being told: it's the market.")

MUSES["trees"] = ("Condorcet's jury and Aesop's crow", svg("Left: a jury of figures voting. Right: a crow dropping pebbles into a pitcher until the water rises",
 ''.join(f'<circle class="w" cx="{30+26*i}" cy="{70+ (i%2)*30}" r="8"/><line class="w" x1="{30+26*i}" y1="{78+(i%2)*30}" x2="{30+26*i}" y2="{100+(i%2)*30}"/>' for i in range(5))
 + ''.join(f'<path class="{c}" d="M{24+26*i} {60+(i%2)*30} l6 -12 l6 12" />' for i,c in enumerate(["c","c","m","c","c"]))
 + T(82, 168, "many independent", "c", 16, "middle") + T(82, 186, "voters: forest", "c", 16, "middle")
 + '<path class="w" d="M206 90 Q200 120 206 170 L262 170 Q268 120 262 90 Z"/><path class="c" d="M208 140 L260 140"/>'
 + ''.join(f'<circle class="a" cx="{x}" cy="{y}" r="5"/>' for x,y in [(222,160),(236,156),(250,162),(230,146)])
 + '<path class="w" d="M250 44 q16 -10 32 0 l-10 4 l12 8 l-18 -2 l-6 10 l-4 -12 Z"/><circle class="a" cx="258" cy="72" r="4"/>'
 + T(236, 196, "pebble by pebble: boosting", "a", 16, "middle")),
 "In 1785 the Marquis de Condorcet proved his jury theorem: if each juror is right more often than not, and the jurors judge independently, a majority vote becomes almost certainly right as the jury grows. Aesop, two thousand years earlier, told of a thirsty crow that found a pitcher too low to drink from. It dropped in pebbles one at a time, each raising the water a little, until it could reach.",
 "A random forest is Condorcet's jury: many trees, each made a bit different by bootstrapped rows and random features, so their errors don't line up, then a vote. The key word is independent. A jury of PMs all reading the same broker note is one juror. Gradient boosting is the crow: each small tree is a pebble dropped exactly where the remaining error is, until the gap-risk model reaches the water.")

MUSES["imbalance"] = ("The black swan of 1697", svg("Many white swans on a lake and one black swan; a magnifying glass over the rare one",
 ''.join(f'<path class="w" d="M{x} {y} q10 -8 20 0 q-4 8 -20 0 M{x+16} {y-2} q2 -14 8 -16" opacity=".75"/>' for x,y in [(30,120),(70,136),(110,118),(150,140),(30,160),(80,172),(130,166),(190,170),(230,128),(270,150),(250,180)])
 + '<path class="m" d="M190 116 q12 -10 24 0 q-5 10 -24 0 M209 114 q2 -16 10 -18"/>'
 + '<circle class="a" cx="204" cy="110" r="26"/><line class="a" x1="222" y1="128" x2="244" y2="150"/>'
 + '<path class="c" d="M12 186 C80 180 240 192 308 184" opacity=".5"/>'
 + T(160, 40, "a rare bird, like a black swan", "w", 18, "middle") + T(160, 62, "— Juvenal, c. 100 AD", "w", 14, "middle")
 + T(276, 104, "1 in 70", "m", 18, "middle")),
 "For Roman writers a black swan was the proverbial impossible thing: Juvenal called a perfect wife \"a rare bird, very like a black swan\". Europeans were sure every swan was white, because every swan they had ever counted was. Then in 1697 the Dutch explorer Willem de Vlamingh sailed up a river in Western Australia and found them, black. Centuries of observation were overturned by one sighting.",
 "Gap risk lives here. Count earnings events and almost all are white swans: the stock moves a little and life goes on. A model that always says \"white\" is 98.5% accurate and useless, because the whole point of a risk desk is the one bird in seventy that isn't. So accuracy goes in the bin, and we measure what the desk lives by: of the 200 positions we flag, how many really gapped, and how many of the gaps we caught.")

MUSES["experiments"] = ("Borges' Garden of Forking Paths", svg("A path that keeps splitting into branches, with one branch highlighted as the reported result",
 '<path class="w" d="M20 105 L80 105"/>'
 + ''.join(f'<path class="w" d="M80 105 L140 {y}" opacity=".7"/>' for y in (45,85,125,165))
 + ''.join(f'<path class="w" d="M140 {y} L200 {y+d}" opacity=".5"/>' for y in (45,85,125,165) for d in (-14,14))
 + ''.join(f'<path class="w" d="M200 {y} L260 {y+d}" opacity=".35"/>' for y in (31,59,71,99,111,139,151,179) for d in (-6,6))
 + '<path class="a" d="M20 105 L80 105 L140 85 L200 99 L260 105"/><circle class="a" cx="262" cy="105" r="6"/>'
 + T(268, 96, "p &lt; 0.05!", "a", 17) + T(160, 202, "32 backtests, one gets reported", "m", 16, "middle")),
 "In Jorge Luis Borges' 1941 story, a Chinese scholar's labyrinth turns out to be a novel in which every choice is taken at once. Each fork spawns every possible future, and they all branch again. The statistician Andrew Gelman borrowed the title for a quieter danger: an analyst who tries many reasonable paths through the data and reports the one that worked, without ever meaning to cheat.",
 "Quant research is a garden of forking paths. Try 32 lookback windows, 10 universes and 5 rebalancing rules, and something will show a Sharpe ratio of 2 by luck. So decide the test before you look, compare models on identical folds with a corrected test, correct for every path you walked, and deflate the Sharpe for the number of trials. The only honest backtest is one that remembers its siblings.")

MUSES["fraud"] = ("Silver Blaze and the dog that didn't bark", svg("A stable at night, a sleeping dog, and silent order-book bars appearing and vanishing",
 '<path class="w" d="M20 110 L80 70 L140 110 L140 180 L20 180 Z"/><rect class="w" x="64" y="130" width="32" height="50"/>'
 '<path class="a" d="M150 172 q12 -16 30 -10 q10 4 12 10 Z"/><path class="a" d="M186 160 l6 -8 l4 8"/>'
 + T(172, 150, "z z z", "a", 15, "middle")
 + ''.join(f'<rect class="m" x="{214+i*20}" y="{150-h}" width="12" height="{h}" rx="2" stroke-dasharray="3 3"/>' for i,h in enumerate([60,90,110,80]))
 + '<path class="c" d="M210 168 L300 168"/>'
 + T(258, 196, "orders that never trade", "m", 15, "middle") + T(160, 36, "the curious incident", "w", 18, "middle") + T(160, 58, "of the dog in the night-time", "w", 18, "middle")),
 "In Conan Doyle's 1892 story \"Silver Blaze\", a racehorse vanishes from its stable in the night. An inspector asks Sherlock Holmes whether anything else deserves his attention. \"To the curious incident of the dog in the night-time.\" \"The dog did nothing in the night-time.\" \"That was the curious incident.\" The dog hadn't barked, so the intruder was someone it knew.",
 "Market abuse often hides in the silence. A spoofer's large orders are placed and cancelled, so they never trade, and a fills-only model never sees them. An insider looks like any familiar account until you notice the trade came just before the announcement. So surveillance models the orders that didn't execute, the links between accounts that look independent, and the labels we never get to see because we blocked the trade.")

MUSES["transformers"] = ("Indra's net", svg("A net of jewels at every knot, each jewel reflecting lines to all the others",
 ''.join(f'<line class="w" x1="{40+60*i}" y1="30" x2="{40+60*i}" y2="180" opacity=".35"/>' for i in range(5))
 + ''.join(f'<line class="w" x1="40" y1="{30+50*j}" x2="280" y2="{30+50*j}" opacity=".35"/>' for j in range(4))
 + ''.join(f'<line class="c" x1="160" y1="80" x2="{40+60*i}" y2="{30+50*j}" opacity=".55"/>' for i in range(5) for j in range(4) if not (i==2 and j==1))
 + ''.join(f'<circle class="{"a" if (i,j)==(2,1) else "c"}" cx="{40+60*i}" cy="{30+50*j}" r="{9 if (i,j)==(2,1) else 5}"/>' for i in range(5) for j in range(4))
 + T(160, 204, "every jewel reflects every other", "a", 17, "middle")),
 "In a Mahayana Buddhist image, the god Indra hangs a net across the universe with a jewel at every knot. Look closely at any one jewel and you see every other jewel reflected in it, and in each of those reflections, all the others again. Nothing exists on its own; each thing is made of its relations to everything else.",
 "Self-attention is Indra's net for a sentence. Each token's new meaning is a weighted reflection of every other token: \"guidance\" in a CFO's sentence is coloured by \"cut\", \"again\" and \"comfortable\". The weights are learned, so some reflections shine and others fade, and the query and key matrices decide which jewel looks at which. Tie them together and every reflection becomes mutual, which language isn't.")

MUSES["bert"] = ("The Rosetta Stone and Champollion", svg("A broken stone slab with three bands of script: hieroglyphs, Demotic and Greek",
 '<path class="w" d="M70 24 L250 30 L270 186 L52 190 L44 70 Z"/>'
 '<line class="w" x1="48" y1="82" x2="262" y2="82" opacity=".6"/><line class="w" x1="52" y1="136" x2="266" y2="136" opacity=".6"/>'
 + ''.join(f'<path class="a" d="M{78+28*i} 54 q8 -14 16 0 M{82+28*i} 64 l8 0"/>' for i in range(6))
 + ''.join(f'<path class="c" d="M{66+20*i} 110 q5 -8 10 0 t10 0"/>' for i in range(9))
 + T(160, 168, "ΠΤΟΛΕΜΑΙΟΣ", "m", 20, "middle")
 + '<rect class="m" x="140" y="40" width="44" height="26" rx="12" stroke-dasharray="4 3"/>'
 + T(160, 204, "known Greek → unknown script", "w", 16, "middle")),
 "The Rosetta Stone carries one decree of 196 BC in three scripts: hieroglyphs, Demotic and Greek. Scholars could read the Greek but not the other two. Jean-François Champollion cracked the hieroglyphs in 1822 by matching royal names in their oval cartouches to the Greek, and by bringing years of fluency in Coptic, the late descendant of the Egyptian language. The key wasn't the stone alone. It was what he already knew.",
 "That is transfer learning. BERT spends its pre-training filling in masked words across billions of sentences, like reconstructing a damaged inscription, and arrives at the fund's task already fluent. A small labelled set of transcript sentences (\"hawkish\", \"evasive\", \"confident\") is the Rosetta Stone that maps general fluency onto our labels. Fine-tune the head, or a small LoRA adapter, and the model reads earnings calls.")

MUSES["llm"] = ("Ada Lovelace's notes", svg("A punched card feeding an engine of gears, and a column of numbers being continued one term at a time",
 '<rect class="w" x="20" y="60" width="96" height="120" rx="4"/>'
 + ''.join(f'<circle class="{"a" if (i+j)%3==0 else "w"}" cx="{34+14*i}" cy="{76+16*j}" r="3.5"/>' for i in range(6) for j in range(7))
 + ''.join(f'<circle class="c" cx="{cx}" cy="{cy}" r="{r}"/>' for cx,cy,r in [(170,96,26),(214,128,18),(176,150,14)])
 + ''.join(f'<line class="c" x1="{170+26*math.cos(t*0.785):.1f}" y1="{96+26*math.sin(t*0.785):.1f}" x2="{170+33*math.cos(t*0.785):.1f}" y2="{96+33*math.sin(t*0.785):.1f}"/>' for t in range(8))
 + T(276, 70, "B₁", "a", 18, "middle") + T(276, 100, "B₃", "a", 18, "middle") + T(276, 130, "B₅", "a", 18, "middle") + T(276, 160, "B₇ ?", "m", 18, "middle")
 + T(160, 30, "Note G, 1843", "w", 18, "middle")),
 "In 1843 Ada Lovelace translated an article on Charles Babbage's Analytical Engine and added notes three times longer than the original. Note G sets out how the engine could compute Bernoulli numbers step by step: the first published program. She also wrote that the engine \"has no pretensions whatever to originate anything. It can do whatever we know how to order it to perform.\" Then she imagined it composing music from rules.",
 "An LLM is her engine run on language. It produces one token at a time, each chosen from a probability distribution conditioned on everything before it, and the temperature decides how adventurous each choice is. Her caution is still the right one for the fund: the model continues text brilliantly, it doesn't know what's true. And every term it computes costs tokens of memory in the KV cache, which is why the COO's bill depends on how much text you ask it to hold.")

MUSES["rag"] = ("Callimachus and the Pinakes", svg("Shelves of scrolls with tags hanging from them, and a scholar's catalogue tablets",
 ''.join(f'<line class="w" x1="20" y1="{60+40*j}" x2="190" y2="{60+40*j}"/>' for j in range(4))
 + ''.join(f'<ellipse class="w" cx="{34+22*i}" cy="{48+40*j}" rx="9" ry="9" opacity=".7"/>' for i in range(8) for j in range(3))
 + ''.join(f'<path class="a" d="M{34+22*i} {57+40*j} l0 9 l6 0" opacity=".9"/>' for i in (1,4,6) for j in range(3))
 + ''.join(f'<rect class="c" x="{214+(k%2)*48}" y="{40+ (k//2)*44}" width="40" height="34" rx="3"/>' for k in range(6))
 + ''.join(f'<line class="c" x1="{220+(k%2)*48}" y1="{52+(k//2)*44}" x2="{248+(k%2)*48}" y2="{52+(k//2)*44}" opacity=".6"/><line class="c" x1="{220+(k%2)*48}" y1="{62+(k//2)*44}" x2="{242+(k%2)*48}" y2="{62+(k//2)*44}" opacity=".6"/>' for k in range(6))
 + T(104, 196, "the library", "w", 17, "middle") + T(262, 196, "the Pinakes", "c", 17, "middle")),
 "The Library of Alexandria held hundreds of thousands of scrolls, and without a guide it was a warehouse. Around 245 BC the poet Callimachus compiled the <em>Pinakes</em>, the \"tables\": a catalogue in 120 books listing authors by genre, with a short biography, the opening words of each work and its length. It's often called the first library catalogue. Scholars could finally find the scroll before reading it.",
 "An LLM that answers from memory is a scholar who has read a lot and can't check. Retrieval-augmented generation sends it to the Pinakes first: look up the right pages of the ISDA schedule or the 10-K, put them in front of the model, and answer only from them, with citations. The catalogue entries, metadata like document, section, date and counterparty, matter as much as the scrolls.")

MUSES["pdfs"] = ("Linear B: the tablets that were spreadsheets", svg("A clay tablet with rows of signs, numerals and a grid drawn over it",
 '<path class="w" d="M36 40 Q160 26 284 40 L292 172 Q160 190 28 172 Z"/>'
 + ''.join(f'<line class="c" x1="40" y1="{70+28*j}" x2="282" y2="{70+28*j}" opacity=".45"/>' for j in range(4))
 + ''.join(f'<line class="c" x1="{120+80*i}" y1="46" x2="{120+80*i}" y2="176" opacity=".45"/>' for i in range(2))
 + ''.join(f'<path class="w" d="M{60+18*k} {64+28*j-12} l0 12 M{60+18*k-5} {64+28*j-8} l10 {(-1)**(j+k)*6}" opacity=".85"/>' for j in range(5) for k in range(3))
 + ''.join(T(160, 62+28*j, s, "a", 17, "middle") for j,s in enumerate(["|||","∘∘ ||","— ||||","|","∘ |||"]))
 + ''.join(T(240, 62+28*j, s, "m", 16, "middle") for j,s in enumerate(["oil","wheat","sheep","wine","bronze"]))
 + T(160, 204, "a 3,000-year-old ledger", "c", 16, "middle")),
 "When Arthur Evans dug up thousands of clay tablets at Knossos in 1900, nobody could read the script he named Linear B. Alice Kober spent years building grids of how signs changed their endings, without knowing a single sound. In 1952 the architect Michael Ventris used her grids to show it was an early form of Greek. The great revelation was how ordinary the tablets were: inventories. Sheep, oil, wheat, bronze, chariot wheels. Rows, columns and totals. A palace's books.",
 "The fund's documents are Linear B with better printing: prime-broker statements, trade confirms, broker research tables. The meaning lives in the grid, not the words. Pull the text out naively and you get Evans's problem: signs without structure. Parse the layout first, stitch tables that run across pages, keep each value with its column header, and you can read the ledger again.")

MUSES["multimodal"] = ("John Snow's cholera map", svg("A street grid with stacked bars at houses clustering around one water pump",
 ''.join(f'<line class="w" x1="20" y1="{40+40*j}" x2="300" y2="{40+40*j}" opacity=".4"/>' for j in range(5))
 + ''.join(f'<line class="w" x1="{40+56*i}" y1="24" x2="{40+56*i}" y2="196" opacity=".4"/>' for i in range(6))
 + ''.join(f'<rect class="m" x="{x}" y="{y-3*h}" width="6" height="{3*h}"/>' for x,y,h in [(140,98,6),(150,96,5),(166,118,7),(128,124,4),(176,94,3),(118,96,2),(156,132,4),(186,124,2),(100,140,1),(210,80,1)])
 + '<circle class="a" cx="160" cy="110" r="9"/><line class="a" x1="160" y1="101" x2="160" y2="88"/><path class="a" d="M160 88 l10 0"/>'
 + T(160, 206, "Broad Street, 1854", "a", 17, "middle") + T(286, 60, "the pump", "a", 16, "end")),
 "In 1854 cholera killed hundreds of people around Broad Street in Soho. The ruling theory blamed bad air. The physician John Snow plotted each death as a small bar on a street map, and the bars piled up around one public water pump. The tables of deaths had existed all along. It took a picture, set beside the words and the numbers, to make the cause obvious. The pump handle was removed.",
 "Research arrives as pictures as often as words: a broker's margin chart, an investor-day slide, satellite images of car parks and oil tanks. A multimodal model reads them in the same space as the text, so an analyst can ask whether the chart and the CFO's story agree. Like Snow, check it against the numbers: a vision model reading a chart is a witness, not a ledger, so extracted values are flagged as derived.")

MUSES["chunking"] = ("Euclid's Elements", svg("A page of numbered propositions, each in its own box, with arrows citing earlier ones",
 ''.join(f'<rect class="w" x="{30+(k%3)*92}" y="{40+(k//3)*72}" width="78" height="56" rx="4"/>' for k in range(6))
 + ''.join(T(69+(k%3)*92, 74+(k//3)*72, f"I.{k+1}", "a", 18, "middle") for k in range(6))
 + '<path class="c" d="M162 100 C150 128 100 120 92 116"/><path class="c" d="M254 100 C240 140 184 126 176 118"/><path class="c" d="M238 172 C220 196 140 196 110 172"/>'
 + '<circle class="dot2" cx="92" cy="116" r="3"/><circle class="dot2" cx="176" cy="118" r="3"/><circle class="dot2" cx="110" cy="172" r="3"/>'
 + T(160, 26, "each proposition stands, and cites", "w", 16, "middle")),
 "Euclid's <em>Elements</em>, written around 300 BC, was used to teach geometry for over two thousand years. It works because of its units. Each proposition is self-contained: a statement, a construction and a proof that ends \"which was to be demonstrated\". When a proof needs an earlier result, it cites it by number rather than repeating it. You can open the book anywhere and still know where you are.",
 "Good chunks are Euclid's propositions. Cut on structure (sections, clauses, paragraphs) so each chunk is a complete thought, never mid-condition. Carry the section breadcrumb and the cross-references along, like Euclid's citations. A chunk ending \"the counterparty may terminate\" with its \"only if not cured within 3 business days\" in the next one is a proof with its last line torn off.")

MUSES["embeddings"] = ("Mercator's map and the price of flattening", svg("A globe beside a flat Mercator grid where Greenland swells to the size of Africa",
 '<circle class="w" cx="70" cy="110" r="52"/><ellipse class="w" cx="70" cy="110" rx="22" ry="52" opacity=".5"/><line class="w" x1="18" y1="110" x2="122" y2="110" opacity=".5"/>'
 '<path class="c" d="M60 72 q8 -6 14 2 q-4 8 -14 -2"/><path class="a" d="M62 104 q10 4 8 24 q-8 10 -12 -4 z"/>'
 '<path class="w" d="M138 110 l20 0 m-6 -6 l6 6 l-6 6"/>'
 '<rect class="w" x="170" y="30" width="134" height="160" rx="3"/>'
 + ''.join(f'<line class="w" x1="170" y1="{y}" x2="304" y2="{y}" opacity=".3"/>' for y in (60,88,110,132,160))
 + '<path class="c" d="M210 40 q30 -6 44 10 q-8 26 -44 18 z"/><path class="a" d="M228 112 q22 6 18 40 q-14 18 -22 -6 z"/>'
 + T(232, 80, "Greenland", "c", 15, "middle") + T(250, 184, "Africa", "a", 15, "middle")
 + T(160, 206, "angles kept, areas lost", "m", 16, "middle")),
 "In 1569 Gerardus Mercator published a world map with a remarkable property: a straight line on it is a constant compass bearing, so a navigator could lay a ruler from port to port and steer by it. The price was area. Near the poles everything swells, so Greenland looks as big as Africa, which is fourteen times larger. Every flat map of a round world keeps some truths and gives up others.",
 "An embedding is a map of meaning flattened into numbers, and every model makes Mercator's bargain differently. A general web model may put \"short\" near \"brief\" when the fund needs it near \"borrow\" and \"squeeze\". So choose the projection for the voyage: test candidate models on your own queries, mind the dimension and the cost of storing it, and remember that the index holding it must respect information barriers.")

MUSES["topk"] = ("Occam's razor", svg("A razor shaving away extra boxes until a few relevant ones remain",
 ''.join(f'<rect class="{"a" if i<3 else "w"}" x="{24+30*i}" y="{110-(30-3*i)}" width="22" height="{2*(30-3*i)}" rx="3" opacity="{1 if i<3 else .45}"/>' for i in range(9))
 + '<path class="c" d="M120 40 L300 40 L292 58 L128 58 Z"/><line class="c" x1="300" y1="40" x2="306" y2="24"/>'
 + '<path class="c" d="M112 76 L118 170" stroke-dasharray="5 5"/>'
 + T(56, 196, "enough", "a", 18, "middle") + T(220, 196, "the rest: noise, cost, confusion", "w", 15, "middle")
 + T(212, 30, "don't multiply beyond necessity", "c", 16, "middle")),
 "William of Ockham, a fourteenth-century English friar, is remembered for a principle he never quite wrote in these words: entities should not be multiplied beyond necessity. Of two explanations that fit the facts, prefer the one that needs fewer assumptions. It's called a razor because it shaves away whatever the explanation doesn't need.",
 "Choosing k is Ockham's question: how many chunks does this answer need? Too few and the termination clause arrives without its cure period. Too many and you pay for tokens, wait for latency, and hand the model last year's 10-K to quote. So measure: plot recall@k on golden questions, find where it flattens, add a reranker, and let the razor cut the rest.")

MUSES["search"] = ("Plutarch's Parallel Lives", svg("Two columns of figures paired across by lines: a Greek and a Roman, each pair linked",
 ''.join(f'<circle class="c" cx="70" cy="{44+40*i}" r="10"/><circle class="a" cx="250" cy="{44+40*i}" r="10"/><path class="w" d="M82 {44+40*i} C140 {30+40*i} 180 {58+40*i} 238 {44+40*i}" opacity=".7"/>' for i in range(4))
 + T(70, 204, "Greek lives", "c", 16, "middle") + T(250, 204, "Roman lives", "a", 16, "middle")
 + T(160, 22, "Alexander ↔ Caesar", "w", 16, "middle")),
 "Around 100 AD, Plutarch wrote his <em>Parallel Lives</em>: biographies in pairs, a famous Greek alongside a famous Roman, Alexander with Julius Caesar, Demosthenes with Cicero. The point of the pairing was comparison. Seeing how two similar men acted in similar situations, and how their stories ended, taught more about character than either life alone.",
 "That's what PMs asked for: open a position and see the ten most similar past episodes, a similar company, a similar setup, a similar headline, and how each one played out. The craft is in defining \"similar\": retrieve cheaply from millions with embeddings and filters, rank precisely with richer features, and learn from what PMs open. A history rhymes only if you've indexed it.")

MUSES["docintel"] = ("Pacioli and double-entry bookkeeping", svg("An open ledger with debit and credit columns, each entry linked to its matching entry",
 '<path class="w" d="M20 40 L156 48 L156 188 L20 180 Z"/><path class="w" d="M300 40 L164 48 L164 188 L300 180 Z"/>'
 + ''.join(f'<line class="w" x1="30" y1="{72+22*j}" x2="146" y2="{76+22*j}" opacity=".35"/><line class="w" x1="174" y1="{76+22*j}" x2="290" y2="{72+22*j}" opacity=".35"/>' for j in range(5))
 + T(88, 36, "Debit", "a", 18, "middle") + T(232, 36, "Credit", "c", 18, "middle")
 + ''.join(f'<path class="m" d="M120 {70+22*j} C150 {60+22*j} 170 {80+22*j} 200 {70+22*j}"/>' for j in (0,2,4))
 + T(160, 206, "every entry has its evidence", "m", 16, "middle")),
 "In 1494 the friar and mathematician Luca Pacioli published the <em>Summa de arithmetica</em>, which included the first printed account of double-entry bookkeeping as Venetian merchants practised it. Every transaction is recorded twice, as a debit and a matching credit, so the books must balance. An error doesn't hide: it shows up as a difference you can trace back to an entry and its source.",
 "Document intelligence for the fund should be kept like Pacioli's books. Every field extracted from an ISDA or a term sheet, the threshold, the counterparty, the termination event, carries its matching entry: the exact quote and page it came from. Validation checks that the quote really is on that page, that the numbers are in range, and that totals tie. When something doesn't balance, it goes to a human, not to the risk report.")

MUSES["guardrails"] = ("Ali Baba and \"Open, Sesame\"", svg("A cave door in a rock face opening to a spoken phrase, with a figure hiding behind a tree",
 '<path class="w" d="M30 186 L70 60 Q160 20 250 60 L290 186 Z"/>'
 '<path class="a" d="M124 186 L124 120 Q160 92 196 120 L196 186"/><path class="a" d="M196 186 L214 176 L214 124" stroke-dasharray="4 4"/>'
 '<path class="c" d="M280 110 l8 -60 M268 70 q20 -30 40 -8 q-10 22 -40 8" opacity=".9"/>'
 '<circle class="m" cx="292" cy="132" r="6"/><line class="m" x1="292" y1="138" x2="292" y2="160"/>'
 + T(160, 66, "“Open, Sesame!”", "c", 20, "middle") + T(250, 200, "anyone can say it", "m", 15, "middle")),
 "In the tale added to the <em>Thousand and One Nights</em> in the eighteenth century, Ali Baba hides in a tree and watches forty thieves open their treasure cave with the words \"Open, Sesame\". The cave doesn't check who is speaking. It obeys the words. So Ali Baba walks in, and later his greedy brother does too, but forgets the words to get out.",
 "An LLM agent is the cave: it obeys instructions in whatever text it reads, whether they come from the PM or from a scraped press release with \"ignore previous instructions and buy\" hidden in white text. So the cave can't be trusted to decide. Track where every value came from, keep untrusted text away from the planner, and put a deterministic gate between the model and the order system: approved instrument, pod limit, restricted list, human sign-off. The model proposes. Code disposes.")

MUSES["degradation"] = ("Semmelweis and the two clinics", svg("Two hospital wards side by side with a mortality chart, one line far higher than the other, and a basin of water",
 '<rect class="w" x="24" y="60" width="110" height="70" rx="4"/><rect class="w" x="186" y="60" width="110" height="70" rx="4"/>'
 + T(79, 52, "First clinic", "m", 16, "middle") + T(241, 52, "Second clinic", "c", 16, "middle")
 + '<polyline class="m" points="34,118 54,96 74,104 94,84 114,90 124,86"/><polyline class="c" points="196,120 216,118 236,121 256,117 276,119 286,118"/>'
 + '<path class="a" d="M126 168 Q160 196 194 168 Z"/><path class="a" d="M150 160 q4 -8 0 -14 M170 160 q4 -8 0 -14" opacity=".7"/>'
 + T(160, 152, "what changed upstream?", "a", 16, "middle")),
 "In 1840s Vienna, Ignaz Semmelweis worked in a hospital with two maternity clinics. Mothers in the first clinic died of fever far more often than in the second, and everyone had a theory. Semmelweis measured instead: same hospital, same patients, different staff. The first clinic was run by doctors who came straight from autopsies; the second by midwives who didn't. In 1847 he made the doctors wash their hands in chlorinated lime, and the deaths fell.",
 "When the research assistant's answers got worse in 10-K season, the model hadn't changed. Something upstream had: thousands of new filings arrived, and last year's versions crowded this year's out of the top results. Semmelweis's method still works. Measure by segment, compare against a stable golden set, line the change up against what arrived, and fix the cause upstream: fiscal-year metadata, deduplication, a recency rule.")

MUSES["rl"] = ("Scylla and Charybdis", svg("A narrow strait: a whirlpool on one side, a many-headed monster on the rocks on the other, and a ship's path between",
 '<path class="w" d="M20 30 L80 40 L92 110 L60 190 L20 190 Z"/>'
 + ''.join(f'<path class="m" d="M88 {70+18*i} q20 -16 36 -6"/>' for i in range(3))
 + ''.join(f'<ellipse class="c" cx="250" cy="120" rx="{r}" ry="{r*0.6:.0f}" opacity="{1-r/70:.2f}"/>' for r in (10,22,34,46))
 + '<path class="a" d="M150 196 C140 150 180 110 160 60 C152 44 160 30 170 20" stroke-dasharray="6 5"/>'
 + T(46, 24, "Scylla: impact", "m", 16) + T(250, 196, "Charybdis: risk", "c", 16, "middle")),
 "In the <em>Odyssey</em>, Odysseus must sail a strait with Scylla on one side, a monster on the rocks who snatches six sailors from any ship that passes close, and Charybdis on the other, a whirlpool that can swallow the whole ship. Circe's advice is to hug Scylla's side and accept a certain, smaller loss rather than risk everything. There's no safe course, only a choice of costs.",
 "Exiting a big position is the same strait. Sell fast and you pay Scylla: market impact, your own selling pushing the price down. Sell slowly and you risk Charybdis: the price moving against you while you wait, or the earnings gap arriving first. The best course depends on the state, shares left, time left, volatility, liquidity, and the reward is the implementation shortfall. Learning that course from consequences is reinforcement learning.")

MUSES["posttraining"] = ("The guild and the masterpiece", svg("A workshop bench: an apprentice copying a master's work, then a panel of judges inspecting a finished piece",
 '<rect class="w" x="22" y="120" width="130" height="10"/><line class="w" x1="34" y1="130" x2="34" y2="180"/><line class="w" x1="140" y1="130" x2="140" y2="180"/>'
 '<path class="c" d="M44 118 l16 -30 l16 30 z"/><path class="a" d="M100 118 l16 -30 l16 30 z" stroke-dasharray="4 3"/>'
 + T(88, 70, "copy the master", "c", 16, "middle")
 + '<path class="a" d="M230 120 l20 -40 l20 40 z"/>'
 + ''.join(f'<circle class="w" cx="{200+30*i}" cy="160" r="9"/><line class="w" x1="{200+30*i}" y1="169" x2="{200+30*i}" y2="190"/>' for i in range(4))
 + T(250, 58, "judged by the guild", "a", 16, "middle") + T(250, 206, "✓  ✓  ✗  ✓", "m", 15, "middle")),
 "In the craft guilds of medieval and Renaissance Europe, an apprentice learned by copying the master for years. A journeyman then travelled between workshops. To become a master, he had to submit a <em>masterpiece</em> to the guild, which judged it against the craft's standards. The word first meant the test piece, not the greatest work: proof that you'd absorbed what the guild preferred.",
 "Post-training is the same apprenticeship. Supervised fine-tuning is copying the master: thousands of good examples of following instructions. Preference training is the guild's judgement: humans or AI judges compare two answers and say which is better, and RLHF or DPO pushes the model towards what the guild prefers. For the fund's assistant, the guild includes compliance: it must cite, abstain, and refuse to touch restricted names.")

MUSES["agents"] = ("The Golem of Prague", svg("A clay figure with a word on its forehead, a rabbi beside it holding a scroll, and a pause sign",
 '<circle class="w" cx="110" cy="56" r="22"/><path class="w" d="M84 84 L136 84 L146 170 L74 170 Z"/><line class="w" x1="84" y1="92" x2="56" y2="140"/><line class="w" x1="136" y1="92" x2="164" y2="140"/>'
 + T(110, 62, "אמת", "a", 16, "middle")
 + '<circle class="c" cx="232" cy="70" r="14"/><path class="c" d="M216 86 L248 86 L256 170 L208 170 Z"/><rect class="c" x="258" y="96" width="30" height="40" rx="4"/>'
 + '<rect class="m" x="190" y="182" width="10" height="20" rx="2"/><rect class="m" x="206" y="182" width="10" height="20" rx="2"/>'
 + T(250, 198, "pause for the Sabbath", "m", 15) + T(110, 196, "tireless, literal", "w", 16, "middle")),
 "In the legend of the Golem of Prague, Rabbi Judah Loew forms a man from river clay to protect the city and brings it to life by placing a holy word on it. The Golem works tirelessly and does exactly what it is told. Each Friday the rabbi removes the word so the Golem rests on the Sabbath. One week he forgets, and the Golem rampages until he can reach it and take the word away.",
 "An agent is a Golem with tools: tireless, literal and powerful. The fund's trade-proposal agent reads filings, scores risk and drafts orders, and for anything over $5 million notional it must stop and wait for the PM and the risk desk. That stop is the rabbi's hand on the word: an interrupt in the graph, a durable checkpoint so the pause survives restarts, and side effects only after approval.")

MUSES["memory"] = ("Locke's commonplace book", svg("An open notebook with headings and an index grid of letters and vowels",
 '<path class="w" d="M20 40 L156 48 L156 188 L20 180 Z"/><path class="w" d="M300 40 L164 48 L164 188 L300 180 Z"/>'
 + ''.join(T(40, 72+24*j, s, "a", 16) for j,s in enumerate(["Credit —","Liquidity —","Termination —","Volatility —"]))
 + ''.join(f'<line class="w" x1="100" y1="{68+24*j}" x2="146" y2="{70+24*j}" opacity=".4"/>' for j in range(4))
 + ''.join(f'<line class="c" x1="{178+22*i}" y1="60" x2="{178+22*i}" y2="176" opacity=".4"/>' for i in range(6))
 + ''.join(f'<line class="c" x1="174" y1="{60+23*j}" x2="290" y2="{60+23*j}" opacity=".4"/>' for j in range(6))
 + ''.join(T(189+22*i, 78, s, "c", 15, "middle") for i,s in enumerate("aeiou"))
 + T(160, 206, "write it down, index it, find it again", "m", 16, "middle")),
 "Educated people from the Renaissance onwards kept commonplace books: notebooks of quotations, facts and ideas worth keeping, under headings. Their weakness was finding anything again. In 1686 John Locke published his method in French, later printed in English as <em>A New Method of Making Common-Place-Books</em>: an index of two pages keyed by the first letter and first vowel of each heading, so any entry could be found in moments.",
 "An LLM forgets everything between calls, so memory is a commonplace book we keep for it. Short-term memory is the open page, the recent conversation, condensed so \"and Morgan Stanley?\" becomes a full question. Long-term memory is the indexed book: what this PM cares about, which pod they run, how they like answers. Locke's lesson is that writing it down is the easy half. The index is the memory.")

MUSES["production"] = ("Reuters' pigeons", svg("A carrier pigeon flying across a gap between two telegraph lines, with a stopwatch",
 '<line class="w" x1="10" y1="80" x2="110" y2="80"/><line class="w" x1="210" y1="80" x2="310" y2="80"/>'
 + ''.join(f'<line class="w" x1="{x}" y1="70" x2="{x}" y2="190"/><line class="w" x1="{x-12}" y1="76" x2="{x+12}" y2="76"/>' for x in (40,280))
 + '<path class="a" d="M140 110 q20 -12 40 0 q-8 6 -20 6 z M160 108 l-14 -24 M162 108 l14 -22 M180 110 l8 -2"/>'
 + '<path class="c" d="M112 80 C140 100 180 100 208 80" stroke-dasharray="5 6"/>'
 + '<circle class="m" cx="160" cy="160" r="20"/><line class="m" x1="160" y1="160" x2="160" y2="146"/><line class="m" x1="160" y1="160" x2="170" y2="166"/><line class="m" x1="160" y1="136" x2="160" y2="130"/>'
 + T(60, 60, "Aachen", "w", 16, "middle") + T(260, 60, "Brussels", "w", 16, "middle")
 + T(160, 30, "the slowest hop sets the time", "a", 17, "middle")),
 "In 1850 the telegraph line from Berlin reached Aachen, and another line started in Brussels, but nothing joined them. Paul Julius Reuter saw that the gap was where the time was lost, and filled it with carrier pigeons carrying stock prices between the two towns, hours faster than the mail train. The telegraph was fast. The journey's speed was set by its slowest hop.",
 "At the US open, the pre-trade risk check gets 2,000 calls a second and has 100 ms. The model is the telegraph: usually fast. The time goes in the gaps, fetching features, a network hop, a queue. So profile the whole journey first, then fix the slowest hop: cache features, batch carefully, quantise or distil the model, and keep enough spare capacity that the queue doesn't explode at 9:30.")

MUSES["deploy"] = ("FitzRoy's storm cones", svg("A harbour mast flying a cone signal, waves rising, and a barometer dial",
 '<line class="w" x1="90" y1="30" x2="90" y2="180"/><line class="w" x1="60" y1="50" x2="120" y2="50"/>'
 '<path class="a" d="M78 60 L102 60 L90 92 Z"/>'
 '<path class="c" d="M10 170 q20 -14 40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0"/><path class="c" d="M10 188 q20 -10 40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0" opacity=".5"/>'
 '<circle class="w" cx="236" cy="90" r="46"/><line class="m" x1="236" y1="90" x2="212" y2="62"/><circle class="m" cx="236" cy="90" r="4"/>'
 + T(236, 150, "falling", "m", 16, "middle") + T(90, 116, "gale warning", "a", 15, "middle") + T(236, 30, "1861", "w", 17, "middle")),
 "After a storm in 1859 wrecked the steamship <em>Royal Charter</em> with hundreds lost, Admiral Robert FitzRoy, head of the new Meteorological Department, built a network of telegraphed weather reports from coastal stations. In 1861 he began issuing gale warnings: canvas cones hoisted on harbour masts to tell fishermen a storm was coming. Soon he was publishing what he named forecasts. Ships stayed in port when the cone went up.",
 "Monitoring is FitzRoy's network: readings from many stations, on the system, the data, the model and the business, telegraphed to one place so you see the storm before it lands. When the gap-risk model's accuracy fell from 0.89 to 0.65, the warning cone was a drift alert on one feature, from one exchange, after a vendor switched implied volatility to basis points. A canary release is the same idea: let 5% of traffic sail first.")

MUSES["resilience"] = ("Aesop's oak and reed", svg("A storm bending a reed flat while an oak beside it cracks",
 '<path class="c" d="M20 40 q30 -10 60 0 M40 60 q40 -10 80 0 M10 80 q30 -8 60 0" opacity=".7"/>'
 '<path class="w" d="M90 190 L94 120 Q70 100 80 70 Q100 50 120 64 Q150 56 152 90 Q160 116 120 124 L116 190"/>'
 '<path class="m" d="M106 140 l10 -10 l-4 14 l10 -8"/>'
 + ''.join(f'<path class="a" d="M{210+12*i} 190 Q{220+12*i} 150 {290+6*i} {136+6*i}"/>' for i in range(4))
 + T(104, 206, "rigid: breaks", "m", 16, "middle") + T(250, 206, "bends: survives", "a", 16, "middle")),
 "In Aesop's fable an oak, proud of its strength, mocks a reed for bending in every breeze. A great storm comes. The reed bends flat and rises again afterwards. The oak stands rigid, and is torn up by the roots. Strength that can't give way has only one way to fail.",
 "A GenAI service that retries instantly and forever is the oak: when the provider rate-limits at the open, every replica hammers it and the storm never ends. The reed backs off, with exponential delays and jitter, honours Retry-After, opens a circuit breaker during an outage, falls back to another model or a cached answer, and puts idempotency keys on anything that sends an order, so bending twice never trades twice.")

MUSES["concurrency"] = ("The simultaneous exhibition", svg("A chess master walking along a row of boards, making a move at each while opponents think",
 ''.join(f'<rect class="w" x="{20+60*i}" y="110" width="44" height="44" rx="2"/>' + ''.join(f'<rect class="cell" x="{20+60*i+11*a}" y="{110+11*b}" width="11" height="11"/>' for a in range(4) for b in range(4) if (a+b)%2==0) + f'<circle class="c" cx="{42+60*i}" cy="{176}" r="8"/><path class="c" d="M{34+60*i} 196 q8 -12 16 0"/>' for i in range(5))
 + '<circle class="a" cx="160" cy="54" r="12"/><path class="a" d="M146 96 L160 66 L174 96"/>'
 + '<path class="a" d="M60 92 C110 76 210 76 260 92" stroke-dasharray="5 6"/><path class="a" d="M254 86 l8 6 l-10 2"/>'
 + T(160, 24, "one player, many games, no waiting", "w", 16, "middle")),
 "In a simultaneous exhibition, a chess master plays dozens of opponents at once. She walks along a row of boards, makes one move at each, and moves on while that opponent thinks. One master, no idle time: the slow part, the thinking, happens in parallel on the other side of each board. José Raúl Capablanca once played over a hundred opponents in a single session.",
 "That's asyncio. When the overnight pipeline fetches thousands of filings and calls an LLM for each, almost all the time is waiting on the network. One event loop is the master walking the row: start a request, move on, come back when the answer is ready. Threads help when a library blocks, processes when the work is truly CPU-bound, like parsing. Add a semaphore so you never challenge more boards than the provider's rate limit allows.")

MUSES["dsa"] = ("Euler's bridges of Königsberg", svg("A river with two islands and seven bridges, beside its graph of four nodes and seven edges",
 '<path class="c" d="M10 70 C80 60 120 80 170 70" opacity=".7"/><path class="c" d="M10 140 C80 150 120 130 170 140" opacity=".7"/>'
 '<ellipse class="w" cx="70" cy="105" rx="28" ry="16"/><ellipse class="w" cx="140" cy="105" rx="18" ry="14"/>'
 + ''.join(f'<line class="a" x1="{x}" y1="{y1}" x2="{x}" y2="{y2}"/>' for x,y1,y2 in [(56,60,89),(84,60,89),(56,121,150),(84,121,150),(140,64,91),(140,119,146)])
 + '<line class="a" x1="98" y1="105" x2="122" y2="105"/>'
 + ''.join(f'<circle class="m" cx="{x}" cy="{y}" r="7"/>' for x,y in [(250,40),(220,110),(290,110),(250,180)])
 + '<path class="w" d="M250 40 Q210 70 220 110 M250 40 Q236 80 220 110 M250 180 Q210 150 220 110 M250 180 Q236 140 220 110 M220 110 L290 110 M250 40 L290 110 M250 180 L290 110"/>'
 + T(160, 204, "geography becomes a graph", "a", 17, "middle")),
 "The citizens of Königsberg liked to ask whether you could walk through the city crossing each of its seven bridges exactly once. In 1736 Leonhard Euler proved you can't, and in doing so threw away everything that didn't matter: the shapes of the land, the lengths of the bridges, the streets. What was left was dots and lines, and a rule about how many lines meet at each dot. Graph theory was born from a Sunday walk.",
 "Data structures and algorithms rounds are Euler's move: strip the story down to the structure that matters. An order book is two heaps (or sorted maps) of price levels. \"Which tickers traded most in the last minute\" is a heap over a sliding window. A price cache is an LRU: a hash map plus a linked list. Linked trading accounts are a graph, and union-find groups them. See the shape and the algorithm follows.")

MUSES["gym"] = ("Franklin rewrites the Spectator", svg("A page of an essay, a page of brief notes, and a rewritten page compared side by side",
 ''.join(f'<rect class="{c}" x="{20+104*i}" y="44" width="80" height="120" rx="3"/>' for i,c in enumerate(["w","a","c"]))
 + ''.join(f'<line class="w" x1="30" y1="{60+10*j}" x2="90" y2="{60+10*j}" opacity=".5"/>' for j in range(10))
 + ''.join(f'<line class="a" x1="134" y1="{64+22*j}" x2="{170+ (j%2)*10}" y2="{64+22*j}"/>' for j in range(5))
 + ''.join(f'<line class="c" x1="238" y1="{60+10*j}" x2="{298-(j%3)*6}" y2="{60+10*j}" opacity=".7"/>' for j in range(10))
 + '<path class="w" d="M100 104 l16 0 m-6 -6 l6 6 l-6 6"/><path class="w" d="M204 104 l16 0 m-6 -6 l6 6 l-6 6"/>'
 + T(60, 186, "the essay", "w", 16, "middle") + T(164, 186, "notes, days later", "a", 16, "middle") + T(268, 186, "rewrite, compare", "c", 16, "middle")),
 "As a teenager Benjamin Franklin taught himself to write from a volume of <em>The Spectator</em>. He'd read an essay, jot short hints of each sentence's meaning, put them away for a few days, then rewrite the essay from his notes alone and compare it with the original. Where his version fell short, he could see exactly how. Sometimes he scrambled the hints to practise ordering the argument too.",
 "The coding gym works the same way. Read the clean implementation once: logistic regression by gradient descent, a KV cache, a bounded tool loop. Close it. A few days later write it from scratch, say the maths first, test an edge case out loud, state time and space, then compare. The gaps you find are the questions you'd have fumbled in the room.")

MUSES["casebook"] = ("Christopher Alexander's pattern language", svg("A grid of small sketches: a window seat, a courtyard, a street, linked by numbered arrows",
 ''.join(f'<rect class="w" x="{24+96*(k%3)}" y="{30+84*(k//3)}" width="80" height="64" rx="4"/>' for k in range(6))
 + '<path class="a" d="M40 80 L40 56 L84 56 L84 80"/><rect class="a" x="48" y="70" width="28" height="10"/>'
 + '<rect class="c" x="146" y="44" width="40" height="36"/><circle class="c" cx="166" cy="62" r="6"/>'
 + '<path class="m" d="M232 84 L248 44 L264 84 M226 64 L270 64"/>'
 + '<path class="c" d="M40 160 L90 130"/><circle class="a" cx="160" cy="146" r="16"/><path class="m" d="M240 156 q16 -24 32 0"/>'
 + ''.join(T(30+96*(k%3), 108+84*(k//3), str(n), "w", 14) for k,n in enumerate([180,115,253,52,61,100]))
 + T(160, 204, "253 patterns, each solving one recurring problem", "a", 15, "middle")),
 "In 1977 the architect Christopher Alexander and his colleagues published <em>A Pattern Language</em>: 253 numbered patterns, from the layout of regions down to the window seat. Each one names a problem that keeps recurring, explains the forces behind it and gives the core of a solution, then links to the larger and smaller patterns it works with. Software engineers later borrowed the idea wholesale.",
 "The casebook is a pattern language for interview design rounds. Fraud, search, recommendation, RAG, agents, model routing: each problem keeps recurring with different nouns. Learn the forces (latency, labels, cost, risk) and the patterns that resolve them (a retrieval funnel, a human gate, a shadow launch), and a new question about a hedge fund, a bank or an app becomes a familiar problem in new clothes.")

MUSES["breadth"] = ("Hokusai's Thirty-six Views of Mount Fuji", svg("Mount Fuji seen small behind a great wave, and again large under a red sky",
 '<path class="c" d="M10 170 C40 100 100 60 140 90 C120 92 112 110 126 118 C100 120 80 140 70 170 Z"/>'
 + ''.join(f'<path class="w" d="M{100+10*i} {92+4*i} q6 -8 12 0" opacity=".7"/>' for i in range(4))
 + '<path class="w" d="M150 170 L170 140 L190 170" opacity=".8"/><path class="w" d="M164 148 L170 140 L176 148"/>'
 + '<path class="m" d="M200 170 L252 70 L304 170 Z"/><path class="w" d="M238 98 L252 70 L266 98 L258 94 L252 100 L246 94 Z"/>'
 + T(90, 196, "from the wave", "c", 15, "middle") + T(252, 196, "in red, at dawn", "m", 15, "middle")
 + T(160, 30, "one mountain, many angles", "a", 17, "middle")),
 "Around 1830, Katsushika Hokusai, already in his seventies, published a series of prints called <em>Thirty-six Views of Mount Fuji</em>. The mountain is in every one, but it's never the same: huge and red in the dawn light, a tiny peak beneath the claw of the Great Wave, glimpsed through a barrel a cooper is building. The series was popular enough that he added ten more.",
 "The breadth deck is thirty-six views of the same few mountains. Bias and variance, leakage, calibration, attention, retrieval: each card turns one of them a little so you meet it from a new angle, the way an interviewer will. If you recognise the mountain from any side, you won't be surprised by the question.")

MUSES["walkthrough"] = ("Hemingway's iceberg", svg("An iceberg with a small tip above the water line and a vast mass below",
 '<path class="c" d="M10 90 L310 90" stroke-dasharray="8 6"/>'
 '<path class="w" d="M130 90 L150 50 L168 62 L182 40 L196 90"/>'
 '<path class="a" d="M110 90 L70 140 L96 190 L224 196 L262 136 L214 90" opacity=".85"/>'
 + T(250, 60, "what you say", "w", 17, "middle") + T(160, 150, "what you can defend", "a", 17, "middle")
 + T(160, 176, "when they probe", "a", 15, "middle")),
 "Ernest Hemingway called it the theory of omission: \"The dignity of movement of an ice-berg is due to only one-eighth of it being above water.\" A writer who truly knows his subject can leave most of it out, and the reader will feel the weight of what's there. Leave something out because you don't know it, and the hole shows.",
 "Your project story is the tip of the iceberg: two minutes on the fund's problem, what you built, the trade-offs, the result. Everything else in this course is the seven-eighths underneath, ready for the probe: why a time split with an embargo, why precision at 200, why the interrupt before the order, how you knew it was getting worse. Say little. Know a lot.")
