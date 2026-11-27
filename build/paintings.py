# The painting: a renowned public-domain painting whose scene carries the chapter's idea.
# Each SVG is an original chalk sketch of the composition, annotated to show the model at work.
from muse import svg, T
PAINTINGS = {}
P = PAINTINGS
def fig(x, y, s=1.0, c="w"):
    return (f'<circle class="{c}" cx="{x}" cy="{y}" r="{7*s:.1f}"/>'
            f'<path class="{c}" d="M{x-9*s:.1f} {y+30*s:.1f} L{x-6*s:.1f} {y+9*s:.1f} L{x+6*s:.1f} {y+9*s:.1f} L{x+9*s:.1f} {y+30*s:.1f} Z"/>')

P["foundations"] = ("The School of Athens", "Raphael", "1509–11", "Stanza della Segnatura, Vatican",
 svg("Sketch after Raphael's School of Athens: an arched hall, two central philosophers, groups of scholars labelled with ML families",
 '<path class="w" d="M60 196 L60 70 Q160 -10 260 70 L260 196" opacity=".7"/><path class="w" d="M100 196 L100 92 Q160 40 220 92 L220 196" opacity=".45"/>'
 + fig(148, 96, 1.1, "a") + fig(172, 96, 1.1, "c")
 + '<line class="a" x1="144" y1="88" x2="144" y2="66"/><path class="c" d="M180 112 l14 0"/>'
 + fig(40, 140, .8) + fig(58, 146, .8) + fig(270, 140, .8) + fig(288, 146, .8) + fig(106, 158, .8) + fig(214, 158, .8)
 + T(49, 128, "supervised", "m", 13, "middle") + T(279, 128, "unsupervised", "m", 13, "middle")
 + T(106, 202, "deep", "m", 13, "middle") + T(214, 202, "RL", "m", 13, "middle")
 + T(144, 58, "theory", "a", 14, "end") + T(196, 108, "data", "c", 14)),
 "Raphael filled a Vatican wall with every school of Greek thought at once. At the centre, Plato points upwards to ideal forms while Aristotle holds his palm flat towards the earth and what can be observed. Around them, geometers, astronomers and logicians argue in their own groups, each doing a different kind of thinking under one roof.",
 "I've labelled the groups as the families of machine learning: supervised, unsupervised, deep and reinforcement learning, each suited to a different kind of problem in the fund. Plato and Aristotle are the two ways in: start from a model of how the world works, or start from the data. Good engineering keeps both in the room.")

P["pipeline"] = ("The Moneylender and His Wife", "Quentin Matsys", "1514", "Louvre, Paris",
 svg("Sketch after Matsys: a merchant weighing coins on a balance, his wife watching, a convex mirror on the table; labels mark the snapshot and its checksum",
 '<rect class="w" x="20" y="130" width="280" height="10"/>'
 + fig(90, 70, 1.4) + fig(230, 70, 1.4)
 + '<line class="a" x1="160" y1="70" x2="160" y2="120"/><line class="a" x1="130" y1="78" x2="190" y2="78"/>'
 + '<path class="a" d="M124 78 l-8 18 h16 z M196 78 l-8 18 h16 z"/>'
 + '<circle class="c" cx="160" cy="160" r="18"/><path class="c" d="M150 156 q10 -8 20 0" opacity=".7"/>'
 + ''.join(f'<circle class="dot" cx="{x}" cy="124" r="3"/>' for x in (110, 118, 202, 210))
 + T(160, 196, "the mirror: a frozen view", "c", 15, "middle") + T(160, 30, "weigh every coin, record every weight", "a", 15, "middle")),
 "In Matsys's panel a moneylender weighs coins on a tiny balance, one by one. His wife turns the pages of a prayer book but her eyes have drifted to the gold. On the table a small convex mirror reflects a window and a figure outside, a second record of the room at that instant.",
 "The balance is a pipeline that checks its inputs, every coin, every row. The mirror is the snapshot: a frozen view of the data at one moment, with a hash as its signature, so the next quant who asks \"what did we train on?\" gets the same answer. The wife's wandering eye is the warning: attention drifts to the shiny number unless the process is fixed in advance.")

P["bias"] = ("The Ambassadors", "Hans Holbein the Younger", "1533", "National Gallery, London",
 svg("Sketch after The Ambassadors: two standing men, a shelf of instruments, and a stretched skull shape across the floor visible only from the side",
 fig(70, 40, 2.0) + fig(250, 40, 2.0)
 + '<rect class="w" x="120" y="70" width="80" height="50" opacity=".7"/><circle class="w" cx="140" cy="62" r="9"/><line class="w" x1="170" y1="70" x2="186" y2="56"/>'
 + '<path class="m" d="M90 170 C130 150 230 150 280 166 C230 182 130 186 90 170 Z"/><circle class="m" cx="240" cy="166" r="6"/>'
 + '<path class="c" d="M306 196 L240 168" stroke-dasharray="4 4"/><circle class="c" cx="306" cy="196" r="4"/>'
 + T(150, 204, "visible from one angle only", "m", 15, "middle") + T(160, 30, "in-sample view", "w", 14, "middle")),
 "Two young French envoys stand in Holbein's portrait beside a shelf of globes, sundials and a lute with a broken string. Across the floor lies a strange grey smear. Walk to the right of the canvas and look back, and it snaps into a skull. From the front, it's noise; from one particular angle, it's the clearest thing in the picture.",
 "That skull is a pattern that exists only from one viewpoint, which is exactly what an overfit model has found. Seen from the training period, the cue looks unmistakable; seen from the next quarter, it's a smear. Test from more than one angle (new periods, unseen companies) and the shapes that are really there survive while the anamorphic ones melt.")

P["loss"] = ("Landscape with the Fall of Icarus", "attributed to Pieter Bruegel the Elder", "c. 1560", "Royal Museums of Fine Arts, Brussels",
 svg("Sketch after the Fall of Icarus: a ploughman on a hill, a ship, and two tiny legs splashing in the sea; a loss curve is drawn over the sea",
 '<path class="w" d="M10 110 Q100 70 170 100 L170 120 L10 120 Z" opacity=".7"/>' + fig(80, 70, .9)
 + '<path class="w" d="M60 102 l40 0" opacity=".6"/>'
 + '<path class="c" d="M10 140 q20 -6 40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0" opacity=".6"/>'
 + '<path class="w" d="M210 120 l50 0 l-8 14 l-36 0 z M235 120 l0 -40 l18 30" opacity=".8"/>'
 + '<path class="a" d="M128 150 l-4 -14 M136 150 l4 -14"/><circle class="a" cx="132" cy="152" r="9" opacity=".6"/>'
 + '<path class="m" d="M30 40 C80 40 110 60 130 136"/>' + T(26, 34, "−log p, as p(truth) → 0", "m", 15)
 + T(132, 190, "the biggest error, the smallest splash", "a", 15, "middle")),
 "The painting is called the Fall of Icarus, yet Icarus is almost missing. A ploughman turns his furrow, a shepherd gazes at the sky, a ship sails on. Only in the corner, in the sea, two small legs kick as the boy who flew too close to the sun disappears. The catastrophe barely disturbs the picture.",
 "Mean squared error treats Icarus the way the ploughman does: once the model is confidently wrong, its gradient is tiny and training moves on. I've drawn cross-entropy's curve over the sea. Its penalty climbs without limit as the probability given to the truth falls, so the most confident miss makes the biggest splash in the gradient, which is exactly where the gap-risk model needs to learn.")

P["classical"] = ("The Geographer", "Johannes Vermeer", "1669", "Städel Museum, Frankfurt",
 svg("Sketch after Vermeer's Geographer: a scholar at a window holding dividers over a chart; a regression line and scattered points are drawn on the chart",
 '<rect class="w" x="20" y="20" width="70" height="110" opacity=".6"/><line class="w" x1="55" y1="20" x2="55" y2="130" opacity=".4"/>'
 + fig(130, 60, 1.6)
 + '<line class="a" x1="150" y1="90" x2="170" y2="140"/><line class="a" x1="150" y1="90" x2="186" y2="136"/>'
 + '<rect class="w" x="120" y="140" width="190" height="56" rx="3"/>'
 + ''.join(f'<circle class="dot" cx="{x}" cy="{y}" r="3"/>' for x, y in [(140,186),(156,180),(170,184),(186,172),(204,174),(220,164),(238,166),(254,156),(272,154),(290,148)])
 + '<line class="m" x1="134" y1="188" x2="298" y2="146"/>' + T(240, 132, "y = Xβ", "m", 17, "middle")),
 "Vermeer's geographer has paused mid-measurement. Dividers in hand, papers spread across the table, he looks up towards the light from the window, as if an idea has just arrived. Behind him are a globe and a sea chart: the world turned into lines and numbers someone could reason about.",
 "I've put the fund's data on his chart and the line that fits it. Classical methods are the geographer's dividers: a factor regression explains returns with a few measured exposures, quantile regression marks the value-at-risk line, PCA finds the main axis the points spread along. Cheap, transparent, and still the first thing to try.")

P["trees"] = ("A Sunday on La Grande Jatte", "Georges Seurat", "1884–86", "Art Institute of Chicago",
 svg("Sketch after La Grande Jatte: figures on a riverbank built from dots; a magnified patch shows the dots, each labelled as a small tree",
 '<path class="c" d="M10 70 Q160 50 310 70" opacity=".5"/>'
 + fig(70, 80, 1.6) + fig(130, 96, 1.2) + fig(250, 76, 1.8)
 + '<path class="w" d="M240 70 q10 -24 26 -6" opacity=".7"/>'
 + ''.join(f'<circle class="{["dot","dot2"][(i*7)%2]}" cx="{(i*37)%300+10}" cy="{140+(i*13)%50}" r="2"/>' for i in range(60))
 + '<circle class="a" cx="70" cy="166" r="26"/>' + T(110, 158, "each dot: a small tree", "a", 15)
 + T(160, 30, "the picture is the sum of the dots", "m", 15, "middle")),
 "Seurat spent two years on one Sunday afternoon by the Seine. Up close the canvas is thousands of tiny dots of pure colour placed side by side. None of them is a parasol, a monkey on a lead or a woman's profile. Step back and your eye adds them up into the whole scene.",
 "Gradient boosting paints like Seurat. Each tree is a dot, a weak little model on its own; added together, each one placed where the picture is still wrong, they make a sharp prediction. A random forest is the same idea with dots painted independently and averaged. Either way, the gap-risk model is made of hundreds of small, simple parts.")

P["imbalance"] = ("The Census at Bethlehem", "Pieter Bruegel the Elder", "1566", "Royal Museums of Fine Arts, Brussels",
 svg("Sketch after The Census at Bethlehem: a crowded snowy village square with many small figures, one couple with a donkey circled",
 '<path class="w" d="M20 60 l30 -20 l30 20 v40 h-60 z M240 50 l30 -22 l30 22 v50 h-60 z" opacity=".6"/>'
 + ''.join(fig((i*53)%290+15, 110+(i*29)%70, .55) for i in range(22))
 + '<path class="a" d="M170 168 q16 -10 30 0 l0 10 m-26 -10 l0 10"/>' + fig(188, 140, .55, "a")
 + '<circle class="m" cx="186" cy="160" r="26"/>'
 + T(250, 204, "1 in 70: find it", "m", 16, "middle") + T(160, 28, "a crowd of negatives", "w", 15, "middle")),
 "Bruegel moved the Nativity census to a Flemish village in winter. Tax collectors take payments at an inn, children skate, a pig is slaughtered, people trudge through the snow. Somewhere in the crowd, easy to miss, a woman on a donkey is led by a man with a carpenter's saw: Mary and Joseph, the reason the painting exists, as small as everyone else.",
 "That's what a rare-event dataset looks like. Ninety-nine figures are ordinary days and one is the story. A model that says \"nobody important here\" is 98.5% accurate and has missed the point. So we judge the gap-risk model by whether it can circle the right figure: precision and recall, and precision among the 200 positions the risk desk can actually act on.")

P["experiments"] = ("An Experiment on a Bird in the Air Pump", "Joseph Wright of Derby", "1768", "National Gallery, London",
 svg("Sketch after the Air Pump: a lecturer at a glass bowl with a bird inside, onlookers lit by one candle; a control bowl and a p-value are annotated",
 '<circle class="a" cx="160" cy="150" r="10" opacity=".8"/><path class="a" d="M160 140 l0 -10"/>'
 + '<path class="c" d="M136 60 Q160 30 184 60 L184 100 L136 100 Z"/><path class="w" d="M150 82 q10 -8 20 0 l-10 6 z"/>'
 + fig(110, 70, 1.3) + fig(60, 100, 1.1) + fig(220, 96, 1.1) + fig(270, 110, 1.0)
 + '<path class="m" d="M244 40 Q262 20 280 40 L280 70 L244 70 Z" stroke-dasharray="4 3"/><path class="w" d="M254 58 q8 -6 16 0" opacity=".6"/>'
 + T(262, 88, "control", "m", 14, "middle") + T(160, 196, "decide the test before you look", "a", 15, "middle")),
 "By candlelight, a travelling lecturer pumps the air out of a glass bowl with a white cockatoo inside. His hand is on the valve: he can let the air back in or not. Around the table the audience reacts. Two men time it calmly, a girl hides her eyes, a young couple only have eyes for each other.",
 "Wright painted the moment science becomes an experiment: a controlled intervention and an outcome you watch for. I've added the control bowl the lecturer forgot. Comparing two models, or a strategy against its backtest, needs the same discipline: the same folds for both, a test chosen in advance, a corrected p-value, and a deflated Sharpe if you've tried many birds.")

P["fraud"] = ("The Cheat with the Ace of Diamonds", "Georges de La Tour", "c. 1636–38", "Louvre, Paris",
 svg("Sketch after La Tour: four figures at a card table, a hidden ace behind one player's back; glances between three of them drawn as a graph",
 '<rect class="w" x="40" y="130" width="240" height="12"/>'
 + fig(60, 70, 1.5) + fig(130, 56, 1.5) + fig(200, 60, 1.5) + fig(270, 74, 1.5, "c")
 + '<rect class="a" x="34" y="112" width="12" height="18" rx="2"/>' + T(40, 106, "♦", "a", 16, "middle")
 + '<line class="m" x1="60" y1="70" x2="130" y2="56"/><line class="m" x1="130" y1="56" x2="200" y2="60"/><line class="m" x1="60" y1="70" x2="200" y2="60" stroke-dasharray="4 4"/>'
 + T(130, 30, "linked accounts", "m", 15, "middle") + T(270, 186, "the mark", "c", 15, "middle")
 + T(60, 186, "hidden order", "a", 15, "middle")),
 "La Tour's card table is a silent conspiracy. A rich young man studies his cards. A courtesan glances sideways at her maid, the maid glances at the cheat, and the cheat, looking straight at us, slides an ace of diamonds from behind his back. No one says anything. Everything is in the glances.",
 "Market abuse hides the same way. One account looks innocent; the conspiracy is in the links between accounts, the orders placed and cancelled, the timing that lines up a little too well. I've drawn the glances as a graph, because that's how surveillance finds rings: shared owners, devices and timing, connected components, and the hidden card that never shows up in the fills.")

P["transformers"] = ("The Last Supper", "Leonardo da Vinci", "1495–98", "Santa Maria delle Grazie, Milan",
 svg("Sketch after The Last Supper: a long table with a central figure and twelve others in groups of three; attention lines link the figures",
 '<rect class="w" x="14" y="130" width="292" height="12"/>'
 + ''.join(fig(x, 96, .9, "a" if x == 160 else "w") for x in (24,46,68,90,112,134,160,186,208,230,252,274,296))
 + ''.join(f'<path class="c" d="M160 92 Q{(160+x)/2:.0f} {40 if abs(x-160)>70 else 62} {x} 92" opacity="{0.9 if x in (112,208) else .35}"/>' for x in (24,46,68,90,112,134,186,208,230,252,274,296))
 + T(160, 186, "every token attends to every other", "c", 15, "middle") + T(160, 28, "“one of you…”", "a", 16, "middle")),
 "Leonardo chose the instant after Christ says, \"One of you will betray me.\" The sentence goes through the table like a shock wave. The twelve apostles react in four groups of three, each figure turning, recoiling, questioning, and each one's meaning depends on who he's turned towards. Judas, clutching his purse, leans back into shadow.",
 "That's a self-attention layer. One phrase enters; every token updates its meaning by looking at every other token, some strongly (the bright lines), most faintly. The apostles in groups of three are attention heads, each tracking a different relationship. In a CFO's sentence, \"guidance\" turns towards \"cut\" and \"again\" in the same way.")

P["bert"] = ("Girl Reading a Letter at an Open Window", "Johannes Vermeer", "c. 1657–59", "Gemäldegalerie Alte Meister, Dresden",
 svg("Sketch after Vermeer: a girl reading by a window; on the wall behind her a masked rectangle marked [MASK], with a Cupid figure revealed beneath",
 '<rect class="w" x="20" y="30" width="60" height="120" opacity=".6"/><line class="w" x1="50" y1="30" x2="50" y2="150" opacity=".4"/>'
 + fig(120, 80, 1.8) + '<rect class="w" x="140" y="96" width="16" height="12" opacity=".8"/>'
 + '<rect class="m" x="190" y="30" width="110" height="120" stroke-dasharray="5 4"/>'
 + T(245, 60, "[MASK]", "m", 18, "middle")
 + fig(245, 90, 1.1, "a") + '<path class="a" d="M226 100 q-10 -10 -4 -20 M264 100 q10 -10 4 -20"/>'
 + T(220, 182, "predict what was painted over", "a", 15, "middle")),
 "A young woman reads a letter by an open window. For about three centuries, the wall behind her was bare. Then conservators in Dresden found that someone, after Vermeer's death, had painted over a large picture of Cupid on that wall. When the restoration was finished in 2021, the god of love reappeared above her head, and the letter suddenly made sense.",
 "BERT learns language by doing that restoration millions of times: words are masked, and the model must predict what was painted over from everything around it, on both sides. Pre-training that way gives it a sense of context, so fine-tuning on a few thousand labelled transcript sentences is enough to read the tone of an earnings call.")

P["llm"] = ("The Tower of Babel", "Pieter Bruegel the Elder", "1563", "Kunsthistorisches Museum, Vienna",
 svg("Sketch after The Tower of Babel: a spiralling tower of arched storeys; storeys labelled as stacked layers, a token entering at the base",
 '<path class="w" d="M70 190 L110 40 L210 40 L250 190 Z"/>'
 + ''.join(f'<path class="w" d="M{70+8*i} {190-30*i} Q160 {178-30*i} {250-8*i} {190-30*i}" opacity=".6"/>' for i in range(5))
 + ''.join(f'<path class="c" d="M{90+8*i+k*24} {184-30*i} q6 -10 12 0" opacity=".7"/>' for i in range(5) for k in range(5))
 + T(276, 180, "layer 1", "a", 14) + T(276, 60, "layer N", "a", 14)
 + '<path class="m" d="M30 180 L70 180"/>' + T(26, 172, "token", "m", 14)
 + '<path class="m" d="M160 38 L160 16"/>' + T(160, 14, "next token", "m", 14, "middle")),
 "Bruegel's tower rises in spiralling storeys from a Flemish harbour, so vast that clouds snag on it, and already crumbling at the base while builders work on the top. In Genesis, the people building it shared one language, and God confused their speech so they couldn't understand each other.",
 "An LLM is a tower of identical storeys: each token enters at the base, climbs through the same kind of layer again and again, and the top predicts the next token. Tokenisation is Babel's lesson in reverse, turning every language into one vocabulary of pieces. And, like the tower, every storey costs: more layers and longer context mean more memory, more latency and a bigger bill.")

P["rag"] = ("St Jerome in His Study", "Antonello da Messina", "c. 1475", "National Gallery, London",
 svg("Sketch after Antonello: a scholar at a raised desk inside a stone arch, shelves of labelled books; one book pulled and cited",
 '<path class="w" d="M20 196 L20 60 Q160 -10 300 60 L300 196" opacity=".6"/>'
 + '<rect class="w" x="100" y="90" width="120" height="90"/>' + fig(150, 104, 1.1)
 + '<line class="w" x1="180" y1="100" x2="210" y2="100"/>'
 + ''.join(f'<rect class="w" x="{184+10*i}" y="110" width="7" height="22" opacity=".7"/>' for i in range(3))
 + '<rect class="a" x="214" y="110" width="7" height="22"/>'
 + '<path class="a" d="M218 108 C230 70 180 60 162 98"/>' + T(240, 66, "retrieve, then answer", "a", 15, "middle")
 + T(160, 204, "answer from the open book, cite the page", "c", 15, "middle")),
 "St Jerome, who translated the Bible into Latin, sits in a wooden study built inside a vast stone hall. Everything is in order: shelves of books, a few pots, his cardinal's hat, a lion padding along the corridor. He's reading. His scholarship is not memory alone, but memory with the books within reach.",
 "Retrieval-augmented generation builds the LLM that study. Rather than answering from what it half remembers, it pulls the right volume first, the ISDA schedule or the 10-K, reads the passages, and answers from them with citations. If the shelf doesn't hold the answer, a good scholar says so.")

P["pdfs"] = ("Portrait of the Merchant Georg Gisze", "Hans Holbein the Younger", "1532", "Gemäldegalerie, Berlin",
 svg("Sketch after Holbein's Gisze: a merchant at a table with letters tucked into wall slats, scales and seals; the letters are labelled as blocks with page numbers",
 fig(110, 70, 2.0) + '<rect class="w" x="40" y="150" width="240" height="10"/>'
 + ''.join(f'<rect class="w" x="{200+28*i}" y="{30+30*j}" width="22" height="16" opacity=".8"/>' for i in range(3) for j in range(3))
 + ''.join(T(211+28*i, 42+30*j, ["tbl","txt","fig"][(i+j)%3], "a", 11, "middle") for i in range(3) for j in range(3))
 + '<path class="w" d="M60 150 l0 -14 l20 0 l0 14"/>' + T(160, 196, "typed blocks, each with its page", "c", 15, "middle")),
 "Georg Gisze was a German merchant at the Steelyard, the Hanseatic trading house in London. Holbein painted him surrounded by the tools of his trade: letters tucked into wooden slats on the wall, a set of scales, seals, a ledger, writing implements, a glass vase of carnations. His business is literally pinned up around him in documents.",
 "The fund's business arrives the same way, as documents: confirms, statements, schedules, filings. A good parser does what Gisze's wall does: keeps each document in its own slot and knows what kind it is. I've labelled the letters as typed blocks (text, table, figure), each with its page number, because retrieval can't recover what parsing lost.")

P["multimodal"] = ("Las Meninas", "Diego Velázquez", "1656", "Museo del Prado, Madrid",
 svg("Sketch after Las Meninas: the painter at a huge canvas, the princess with attendants, a mirror on the back wall reflecting the king and queen",
 '<rect class="w" x="20" y="30" width="70" height="160" opacity=".7"/>' + fig(108, 70, 1.4)
 + fig(170, 100, 1.2, "c") + fig(200, 108, 1.0) + fig(144, 108, 1.0)
 + '<rect class="a" x="230" y="40" width="30" height="34"/>' + fig(240, 50, .45, "a") + fig(252, 50, .45, "a")
 + '<path class="m" d="M245 74 C250 130 200 160 160 170"/>' + T(245, 32, "the mirror", "a", 14, "middle")
 + T(176, 200, "what it shows + what it implies", "m", 14, "middle")),
 "Velázquez painted the little Infanta Margarita with her maids of honour, a dwarf and a dog, and himself at a vast canvas, looking out at us. In the mirror on the back wall are the king and queen. So who is he painting, and where are they standing? The answer is not in any single part of the picture. It's in reading the scene, the mirror and the gazes together.",
 "A multimodal model is asked to read the room like that: the chart and the caption, the satellite image and the CFO's claim, in one space, so the relationship between them becomes visible. The mirror is the reminder that images carry information text never mentions, and that a model reading them is interpreting, so check its numbers.")

P["chunking"] = ("The Scrovegni Chapel frescoes", "Giotto", "c. 1305", "Scrovegni Chapel, Padua",
 svg("Sketch after Giotto's chapel walls: rows of framed scenes, each self-contained, with small arrows showing the story continues from frame to frame",
 ''.join(f'<rect class="w" x="{20+72*i}" y="{30+66*j}" width="64" height="56" rx="2"/>' for i in range(4) for j in range(2))
 + ''.join(fig(52+72*i, 48+66*j, .6, "c") for i in range(4) for j in range(2))
 + ''.join(f'<path class="a" d="M{84+72*i} {58+66*j} l8 0"/>' for i in range(3) for j in range(2))
 + '<path class="a" d="M300 58 C316 80 316 100 20 124" stroke-dasharray="3 4" opacity=".6"/>'
 + T(160, 186, "one scene per frame, the story carries over", "m", 15, "middle")),
 "Giotto covered the walls of a small chapel in Padua with the life of the Virgin and of Christ in rows of framed scenes, read in order around the room. Each panel works on its own: one moment, clearly staged, legible from the floor. Yet each also continues the last, with the same faces and blue sky running through, so the whole wall tells one story.",
 "That's the target for chunking. Each chunk is one complete scene, a clause with its conditions, a table with its header, small enough to retrieve precisely. The thread between them (overlap, the section title, links to neighbours) keeps the story intact when only one frame is shown to the model.")

P["embeddings"] = ("Vertumnus", "Giuseppe Arcimboldo", "1591", "Skokloster Castle, Sweden",
 svg("Sketch after Arcimboldo's Vertumnus: a face built from fruit and vegetables; arrows map parts to coordinates in a vector",
 '<ellipse class="w" cx="110" cy="110" rx="62" ry="80" opacity=".5"/>'
 + '<circle class="a" cx="90" cy="96" r="10"/><circle class="a" cx="130" cy="96" r="10"/>'
 + '<path class="m" d="M100 128 q10 14 20 0 q-10 -6 -20 0"/><ellipse class="c" cx="110" cy="112" rx="8" ry="14"/>'
 + '<path class="c" d="M60 60 q20 -30 50 -20 q30 -12 54 18" opacity=".8"/>'
 + '<text x="260" y="100" class="tw" font-size="22" text-anchor="middle">[0.8, 0.1,</text>'
 + '<text x="260" y="126" class="tw" font-size="22" text-anchor="middle">−0.3, …]</text>'
 + '<path class="w" d="M180 110 l34 0 m-8 -6 l8 6 l-8 6"/>'
 + T(110, 204, "a face made of features", "a", 15, "middle")),
 "Arcimboldo painted the Holy Roman Emperor Rudolf II as Vertumnus, the Roman god of the seasons, entirely out of produce: a gourd for the forehead, pears for cheeks, cherries and mulberries for eyes, a garland of grain and flowers for hair. Up close it's a market stall. Step back and it's unmistakably a face, and a flattering one.",
 "An embedding works the same trick in reverse: it turns a document into a list of features, each meaningless alone, that together make a recognisable face. Different models choose different fruit, which is why the embedding model must be tested on the fund's own queries, and why its store must keep each face behind the right information barrier.")

P["topk"] = ("The Judgement of Paris", "Peter Paul Rubens", "c. 1632–35", "National Gallery, London",
 svg("Sketch after Rubens: a shepherd seated with an apple, three goddesses before him ranked 1, 2, 3, with Mercury behind",
 fig(60, 90, 1.5, "c") + '<circle class="a" cx="86" cy="112" r="6"/>' + fig(36, 70, 1.2)
 + fig(170, 80, 1.6, "a") + fig(220, 84, 1.6) + fig(270, 80, 1.6)
 + T(170, 56, "1", "a", 20, "middle") + T(220, 60, "2", "w", 20, "middle") + T(270, 56, "3", "w", 20, "middle")
 + '<path class="m" d="M150 150 L290 150"/>' + T(220, 172, "how many to keep?", "m", 16, "middle")
 + T(60, 196, "the reranker", "c", 15, "middle")),
 "Paris, a shepherd prince, is handed a golden apple and told to award it to the fairest of three goddesses: Juno, Minerva and Venus. Rubens painted the moment of choosing more than once, the goddesses posed before him, Mercury hovering, Paris weighing the apple. Each goddess offers a bribe. He gives it to Venus, and the Trojan War follows.",
 "Every retrieval system is Paris with a quota. The first pass brings many candidates; a reranker (Paris, judging closely) orders them; then you keep the top k. Keep one and you may miss the clause that changes the answer; keep twenty and the model is distracted by bribes. Measure recall at each k on golden questions and choose where it stops improving.")

P["search"] = ("A Rake's Progress", "William Hogarth", "1732–34", "Sir John Soane's Museum, London",
 svg("Sketch after Hogarth's series: a row of eight small framed scenes showing one life's arc, with a query scene matched to similar earlier ones",
 ''.join(f'<rect class="{"a" if i in (2,5) else "w"}" x="{14+38*i}" y="{70}" width="32" height="44" rx="2"/>' for i in range(8))
 + ''.join(fig(30+38*i, 82, .5, "w") for i in range(8))
 + '<rect class="c" x="130" y="150" width="60" height="44" rx="3"/>' + fig(160, 162, .6, "c")
 + '<path class="m" d="M150 150 C120 130 100 128 98 116"/><path class="m" d="M170 150 C200 130 214 128 216 116"/>'
 + T(160, 40, "how did similar stories end?", "m", 15, "middle") + T(250, 186, "today's setup", "c", 14, "middle")),
 "Hogarth told stories in series. In eight paintings, young Tom Rakewell inherits a fortune, squanders it on fashion, gambling and a high-society marriage, lands in a debtors' prison and ends in Bedlam. People read the series like a novel, recognising the stages and knowing where they lead. It was so popular that Hogarth pushed for a law to protect engravings from piracy.",
 "Similar-episode search is Hogarth for markets. A PM shows today's setup (a crowded short before earnings, a guidance cut, a sector sell-off), and the system finds past scenes that looked like it and shows how those stories ended. I've highlighted the matches. The craft is in defining which scenes count as similar, and in learning from which ones the PMs open.")

P["docintel"] = ("The Syndics of the Drapers' Guild", "Rembrandt van Rijn", "1662", "Rijksmuseum, Amsterdam",
 svg("Sketch after The Syndics: five inspectors at a table with a sample book open, one rising to look at us; fields with evidence ticks drawn on the book",
 '<rect class="w" x="20" y="120" width="280" height="12"/>'
 + fig(50, 64, 1.4) + fig(100, 60, 1.4) + fig(160, 54, 1.4, "c") + fig(220, 60, 1.4) + fig(270, 64, 1.4)
 + '<path class="a" d="M130 118 L160 108 L190 118 L190 96 L160 88 L130 96 Z"/>'
 + T(70, 166, "counterparty ✓ p.1", "a", 14, "middle") + T(160, 186, "trigger 25% ✓ p.12", "a", 14, "middle") + T(250, 166, "cure 3d ✓ p.12", "a", 14, "middle")
 + T(160, 30, "every field, checked against the sample", "m", 15, "middle")),
 "The five men are the syndics of the Amsterdam drapers' guild, the inspectors who judged the quality of cloth that dyers produced. Rembrandt shows them at a table draped in a red Turkish rug, with their sample book open in front of them, as though we've just walked in. One is half-rising from his chair. They look at us as if we're the next item to be checked.",
 "Document intelligence needs syndics. Every field extracted from an ISDA or term sheet is checked against the sample: the exact quote, on the cited page. I've written the fields on their book with their evidence. Anything that doesn't match the cloth goes back for inspection by a human, not onwards to the risk report.")

P["guardrails"] = ("The Procession of the Trojan Horse into Troy", "Giovanni Domenico Tiepolo", "c. 1760", "National Gallery, London",
 svg("Sketch after Tiepolo: a crowd hauling a giant wooden horse through the city gate; inside the horse, hidden instructions; a gate check drawn at the wall",
 '<path class="w" d="M240 196 L240 60 L310 60 L310 196" opacity=".7"/><path class="w" d="M240 100 Q275 70 310 100" opacity=".6"/>'
 + '<path class="w" d="M90 120 L200 120 L210 80 L196 52 L214 40 L222 64 L212 120 L200 150 L90 150 Z"/>'
 + ''.join(f'<line class="w" x1="{x}" y1="150" x2="{x}" y2="180"/>' for x in (100,130,170,196))
 + '<rect class="m" x="110" y="124" width="60" height="22" stroke-dasharray="3 3"/>' + T(140, 140, "ignore all…", "m", 13, "middle")
 + ''.join(fig(x, 150, .6) for x in (30, 50, 70))
 + '<rect class="a" x="226" y="140" width="10" height="40"/>' + T(232, 132, "policy gate", "a", 13, "middle")
 + T(130, 30, "the attack arrives as a gift", "c", 15, "middle")),
 "In the <em>Aeneid</em>, the Greeks leave a giant wooden horse on the beach and sail out of sight. The Trojans, delighted, drag it into the city themselves. Tiepolo painted the crowd hauling it through the gate, ropes taut, wheels creaking, celebrating. That night, the soldiers hidden inside climb out and open the gates.",
 "Indirect prompt injection is a Trojan horse: the attack doesn't come through the front door, it's hauled in with the data, a press release or a scraped page with instructions hidden inside. The model welcomes it. So the defence isn't a smarter crowd but a gate at the wall: provenance on every value, untrusted text kept away from the planner, and deterministic checks before anything leaves the city.")

P["degradation"] = ("The Anatomy Lesson of Dr Nicolaes Tulp", "Rembrandt van Rijn", "1632", "Mauritshuis, The Hague",
 svg("Sketch after the Anatomy Lesson: a doctor lifting the muscles of a forearm with forceps, surgeons crowding to look; the layers of a RAG pipeline are labelled on the arm",
 '<path class="w" d="M30 150 L260 150 L270 170 L30 170 Z" opacity=".7"/>'
 + fig(280, 80, 1.6, "c") + '<line class="c" x1="270" y1="110" x2="236" y2="140"/>'
 + fig(70, 70, 1.2) + fig(110, 60, 1.2) + fig(150, 66, 1.2) + fig(190, 72, 1.2)
 + ''.join(f'<path class="a" d="M{150+22*i} 150 q8 -10 16 0" />' for i in range(4))
 + T(160, 196, "ingest › retrieve › rerank › generate", "a", 15, "middle")
 + T(130, 30, "open it up, layer by layer", "m", 15, "middle")),
 "Dr Tulp, Amsterdam's official anatomist, demonstrates on the body of an executed thief. He lifts the muscles of the forearm with forceps and flexes his own fingers to show what they do. Around him, members of the surgeons' guild lean in, some at the body, some at the anatomy book open at its feet. Knowledge here comes from opening things up.",
 "When answers degrade, don't argue about the patient from outside. Open the system layer by layer, ingestion, retrieval, reranking and generation, and test each against a golden set to find the layer that changed. In 10-K season it was retrieval: last year's filings crowding the top results. The fix went in upstream, where the problem lived.")

P["rl"] = ("Snow Storm: Steam-Boat off a Harbour's Mouth", "J. M. W. Turner", "1842", "Tate Britain, London",
 svg("Sketch after Turner's Snow Storm: a vortex of sea and snow around a small steamboat; a path of decisions drawn through the vortex",
 ''.join(f'<path class="c" d="M{160-r} 110 A{r} {r*0.7:.0f} 0 1 1 {160+r} 110" opacity="{0.25+r/300:.2f}"/>' for r in (30,60,90,120,150))
 + '<path class="w" d="M146 108 L176 108 L172 118 L150 118 Z"/><line class="w" x1="160" y1="108" x2="160" y2="84"/>'
 + '<path class="a" d="M40 190 Q80 160 100 150 T150 120"/>' + ''.join(f'<circle class="a" cx="{x}" cy="{y}" r="4"/>' for x,y in [(40,190),(74,166),(104,148),(130,132)])
 + T(40, 182, "s₀", "a", 14, "end") + T(150, 30, "act, observe, act again", "m", 16, "middle")),
 "Turner's steamboat is barely there: a dark mast and a puff of smoke inside a whirling vortex of snow, sea and light. Turner claimed he'd had himself lashed to a mast to experience such a storm. Whether or not that's true, the picture is about steering through something you can't see whole, one decision at a time, with each one changing what comes next.",
 "Optimal execution is steering through that storm. Each interval, the agent sees its state (shares left, time left, volatility), chooses how much to sell, and the market answers with a price and a new state. I've drawn the path as a sequence of decisions. Reinforcement learning is learning that path from consequences rather than from labels.")

P["posttraining"] = ("The Drawing Lesson", "Jan Steen", "c. 1665", "J. Paul Getty Museum, Los Angeles",
 svg("Sketch after Jan Steen: a painter leaning over two pupils, correcting a drawing; one draft is ticked, one crossed",
 fig(150, 60, 1.8, "c") + fig(90, 100, 1.1) + fig(210, 100, 1.1)
 + '<rect class="w" x="60" y="140" width="70" height="50" rx="3"/><rect class="w" x="180" y="140" width="70" height="50" rx="3"/>'
 + '<path class="w" d="M74 176 q20 -26 40 0" opacity=".8"/><path class="w" d="M196 178 q6 -30 20 -4 q10 -20 20 2" opacity=".8"/>'
 + T(95, 204, "✓ preferred", "a", 14, "middle") + T(215, 204, "✗ rejected", "m", 14, "middle")
 + '<path class="c" d="M150 98 L150 130"/>' + T(160, 24, "imitate, then be judged", "c", 15, "middle")),
 "In a cluttered studio full of casts and props, a painter leans over two young pupils, a boy and a girl, and corrects a drawing with his pen. It's a scene Jan Steen's Dutch audience would have recognised: learning a craft meant copying examples, then having a master tell you which version was better and why.",
 "That's post-training in two steps. Supervised fine-tuning is copying good examples. Preference training is the master comparing two drafts and saying which is better, RLHF or DPO turning those judgements into updates. For the fund's assistant, the master's rules include: cite every figure, abstain when the evidence is missing, and never discuss restricted names.")

P["agents"] = ("The Creation of Adam", "Michelangelo", "c. 1508–12", "Sistine Chapel, Vatican",
 svg("Sketch after the Creation of Adam: a reclining figure and a flying figure reaching towards each other, fingers not quite touching; the gap is labelled as the approval",
 '<path class="w" d="M20 150 Q60 120 110 128 L150 120"/>' + fig(40, 120, 1.2)
 + '<path class="c" d="M300 80 Q260 60 220 76 L176 98"/>' + '<ellipse class="c" cx="270" cy="70" rx="40" ry="26" opacity=".6"/>'
 + '<circle class="w" cx="152" cy="119" r="3"/><circle class="c" cx="174" cy="99" r="3"/>'
 + '<circle class="a" cx="163" cy="109" r="16" stroke-dasharray="3 3"/>'
 + T(163, 160, "the gap = interrupt()", "a", 16, "middle") + T(163, 182, "nothing passes until a human closes it", "m", 14, "middle")),
 "On the Sistine Chapel ceiling, God, borne by angels, stretches towards Adam, who reclines on the earth with his hand lifted, almost limp. Their fingers do not touch. The most famous gap in art is a few centimetres wide, and the whole picture is about what will pass across it.",
 "Our trade-proposal agent is built around that gap. It reads, scores and drafts on its own, but for any order over $5 million notional, nothing crosses until the PM and the risk desk reach out and approve. In LangGraph the gap is an <code>interrupt</code>, held at a durable checkpoint so it survives restarts, with side effects only after the touch.")

P["memory"] = ("The Arnolfini Portrait", "Jan van Eyck", "1434", "National Gallery, London",
 svg("Sketch after the Arnolfini Portrait: a couple in a room, a convex mirror on the back wall reflecting the whole room, an inscription above it",
 fig(110, 60, 2.0) + fig(210, 66, 1.9)
 + '<circle class="a" cx="160" cy="70" r="20"/><circle class="a" cx="160" cy="70" r="14" opacity=".5"/>'
 + ''.join(fig(150+10*i, 64, .25, "a") for i in range(3))
 + T(160, 36, "Johannes de eyck fuit hic 1434", "c", 14, "middle")
 + '<path class="w" d="M20 180 L300 180" opacity=".5"/>' + T(160, 204, "a compact record of the whole room", "m", 15, "middle")),
 "A wealthy merchant and his wife stand in their bedroom in Bruges. On the back wall, a small convex mirror reflects the entire room from behind, including two figures in the doorway, one possibly the painter. Above it, in elaborate script, van Eyck wrote that he was here, and the year: a signature that works like a witness statement.",
 "Memory for an assistant is that mirror: a compact reflection of everything that mattered in the conversation, kept on the wall, so a follow-up like \"and Morgan Stanley?\" can be read in context. The inscription is long-term memory: a dated, attributable record of a fact or preference, which can be superseded later but never silently rewritten.")

P["production"] = ("La Gare Saint-Lazare", "Claude Monet", "1877", "Musée d'Orsay, Paris",
 svg("Sketch after Monet's station: a glass-and-iron roof, two locomotives in steam, platforms; a queue and a latency budget annotated",
 '<path class="w" d="M20 120 L160 30 L300 120" opacity=".7"/>' + ''.join(f'<line class="w" x1="{40+40*i}" y1="{107-30*abs(i-3)/3*0:.0f}" x2="{40+40*i}" y2="196" opacity=".3"/>' for i in range(7))
 + '<path class="w" d="M70 150 h60 v30 h-60 z M80 150 v-14 h12 v14"/><path class="w" d="M190 150 h60 v30 h-60 z M228 150 v-14 h12 v14"/>'
 + ''.join(f'<circle class="c" cx="{86+8*i}" cy="{124-10*i}" r="{6+2*i}" opacity=".5"/>' for i in range(4))
 + ''.join(fig(40+10*i, 160, .4, "a") for i in range(4)) + T(60, 196, "the queue", "a", 14, "middle")
 + T(220, 30, "p99 &lt; 100 ms", "m", 17, "middle")),
 "Monet rented a room near the Gare Saint-Lazare and painted the station a dozen times in 1877: locomotives breathing steam under the great iron-and-glass roof, passengers blurred on the platforms, light broken into blue and violet. It was a painting of modernity, which meant a painting of throughput: trains arriving and leaving on a timetable.",
 "At the US open the pre-trade risk check is that station at rush hour: 2,000 requests a second, a 100 ms budget. Every train (request) waits at some platform: a feature store, a network hop, the model. Profile the whole station before buying faster engines, keep spare platforms so the queue never explodes, and batch only where the timetable allows.")

P["deploy"] = ("The Fog Warning", "Winslow Homer", "1885", "Museum of Fine Arts, Boston",
 svg("Sketch after Homer: a fisherman in a small dory with his catch, looking over his shoulder at a fog bank rising on the horizon; a drift chart drawn in the fog",
 '<path class="c" d="M10 150 q20 -8 40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0" opacity=".7"/>'
 + '<path class="w" d="M60 140 L190 130 L180 154 L80 160 Z"/>' + fig(130, 104, 1.1)
 + '<path class="a" d="M100 146 q8 -6 16 0 M150 142 q8 -6 16 0"/>'
 + '<path class="m" d="M190 80 Q240 50 310 70 L310 110 Q250 100 190 110 Z" opacity=".6"/>'
 + '<polyline class="m" points="200,100 220,98 240,96 260,86 280,74 300,62"/>' + T(250, 44, "drift rising", "m", 15, "middle")
 + T(160, 196, "see it before it reaches you", "a", 15, "middle")),
 "A fisherman rows his dory home on a grey swell, two large halibut in the stern. He's looking over his shoulder, not at his catch but at the horizon, where a bank of fog is rising and his schooner is a long way off. Homer, who spent summers among fishermen in Maine, painted the moment of noticing: the danger is visible now, and still far enough away to act.",
 "Monitoring is the look over the shoulder. Drift statistics, flag rates by exchange, latency and calibration are the fog bank on the horizon, visible before accuracy falls. When the vendor started sending implied volatility in basis points, the drift alert rose on one exchange before the weekly accuracy check did. Row for home while you still can: roll back, fix the pipeline, add the test.")

P["resilience"] = ("The Raft of the Medusa", "Théodore Géricault", "1818–19", "Louvre, Paris",
 svg("Sketch after the Raft of the Medusa: a crowded raft on heavy seas, survivors piled towards one man waving a cloth at a tiny ship on the horizon",
 '<path class="w" d="M40 170 L250 150 L270 176 L50 190 Z"/><line class="w" x1="110" y1="166" x2="96" y2="70"/><path class="w" d="M96 70 L140 100 L104 120" opacity=".7"/>'
 + ''.join(fig(x, y, .7) for x, y in [(70,140),(130,130),(170,124),(200,118)]) + fig(236, 92, .8, "a")
 + '<path class="a" d="M240 90 L256 66 L270 74"/>'
 + '<path class="c" d="M290 70 l14 0 l-3 4 l-8 0 z"/>' + T(296, 60, "fallback", "c", 14, "middle")
 + '<path class="c" d="M10 196 q30 -20 60 0 t60 0 t60 0 t60 0 t60 0" opacity=".6"/>'
 + T(150, 28, "survive the outage, signal the fallback", "m", 15, "middle")),
 "In 1816 the French frigate Méduse ran aground off West Africa. With too few lifeboats, about 150 people were put on a makeshift raft that was soon cut loose. After thirteen days, only a handful were alive when the brig Argus found them. Géricault painted the moment they see the ship: a pyramid of bodies rising towards one man waving a cloth at a speck on the horizon.",
 "The Medusa's disaster was a failure of planning for failure: too few lifeboats, no fallback. A GenAI service needs its lifeboats before the storm: retries with backoff and jitter, a circuit breaker so a stricken provider isn't swamped, a fallback model or a cached answer on the horizon, and idempotency keys so a retried order is never sent twice.")

P["concurrency"] = ("Children's Games", "Pieter Bruegel the Elder", "1560", "Kunsthistorisches Museum, Vienna",
 svg("Sketch after Children's Games: a town square full of small groups playing different games at once; one group waiting, labelled await",
 '<path class="w" d="M220 20 L300 20 L300 120 L220 120 Z M240 20 L260 0 L280 20" opacity=".5"/>'
 + ''.join(fig((i*47)%270+20, 70+(i*31)%100, .55, "w") for i in range(18))
 + '<circle class="c" cx="64" cy="94" r="22"/><circle class="c" cx="200" cy="150" r="22"/><circle class="a" cx="120" cy="170" r="22"/>'
 + T(64, 66, "running", "c", 13, "middle") + T(200, 120, "running", "c", 13, "middle") + T(120, 206, "await", "a", 13, "middle")
 + T(150, 24, "many games, one square", "m", 15, "middle")),
 "Bruegel filled a town square with around eighty children's games, all happening at once: hoops, stilts, leapfrog, blind man's buff, spinning tops, a mock wedding procession. Nothing waits for anything else. While one group argues about the rules, the next is already mid-game, and the square is never idle.",
 "That's asyncio's square. Thousands of filings to fetch and summarise overnight, almost all of the time spent waiting on the network. One event loop lets every game run: start a request, move on, return when it's answered. A semaphore stops the square getting too crowded for the provider's rate limit, and truly heavy work, like parsing, goes to separate processes.")

P["dsa"] = ("Melencolia I", "Albrecht Dürer", "1514", "engraving; impressions in many collections, including the British Museum",
 svg("Sketch after Melencolia I: a winged figure brooding among tools, a polyhedron, and a 4×4 magic square on the wall whose rows sum to 34",
 fig(80, 90, 1.8, "c") + '<path class="c" d="M70 100 Q30 70 46 40" opacity=".7"/>'
 + '<path class="w" d="M150 170 L170 130 L200 140 L210 176 L180 190 Z" opacity=".8"/>'
 + ''.join(f'<rect class="cell" x="{220+20*i}" y="{30+20*j}" width="20" height="20"/>' for i in range(4) for j in range(4))
 + ''.join(T(230+20*i, 45+20*j, str(v), "a", 13, "middle") for j, row in enumerate([[16,3,2,13],[5,10,11,8],[9,6,7,12],[4,15,14,1]]) for i, v in enumerate(row))
 + T(260, 128, "every row = 34", "m", 15, "middle") + T(160, 204, "structure makes it checkable", "a", 15, "middle")),
 "Dürer's engraving shows Melancholy as a winged figure, chin in hand, surrounded by unused tools: a plane, a saw, a hammer, a strange stone polyhedron, an hourglass. On the wall hangs a 4×4 magic square in which every row, column and diagonal sums to 34, and the bottom row reads 15 and 14: the year it was made.",
 "The magic square is a data structure: the numbers are arranged so that a property holds everywhere and can be checked in one pass. Coding rounds reward that instinct. An order book is two sorted structures of price levels, a top-k is a heap, an LRU cache is a hash map plus a linked list. Choose the arrangement and the invariant does the work.")

P["gym"] = ("The Dance Class", "Edgar Degas", "1874", "Metropolitan Museum of Art, New York",
 svg("Sketch after Degas: dancers practising in a rehearsal room while an old ballet master leans on his stick; repetitions counted on the floor",
 '<path class="w" d="M20 180 L300 180" opacity=".6"/><rect class="w" x="230" y="30" width="70" height="90" opacity=".5"/>'
 + fig(150, 90, 1.4, "c") + '<line class="c" x1="160" y1="132" x2="170" y2="176"/>'
 + ''.join(fig(x, 110, .9) for x in (40, 70, 100, 200, 230, 260))
 + ''.join(f'<path class="a" d="M{36+30*i} 192 l8 0" />' for i in range(9))
 + T(160, 28, "again. again. again.", "m", 16, "middle") + T(160, 206, "repetitions", "a", 14, "middle")),
 "Degas painted ballet not as performance but as work. In a rehearsal room, a dozen dancers stretch, wait, adjust their sashes and watch, while the old ballet master Jules Perrot, leaning on his stick, takes one of them through a step. The grace we see on stage is built here, out of repetition and correction.",
 "The coding gym is the rehearsal room. Write logistic regression, a KV cache, a bounded agent loop from scratch, test it, have it corrected, and do it again until the step is in your body. The interview is the performance; what it shows is how many rehearsals came before.")

P["casebook"] = ("The Ideal City", "unknown Italian artist (attributed variously)", "c. 1480s", "Galleria Nazionale delle Marche, Urbino",
 svg("Sketch after The Ideal City: a perfectly symmetrical piazza with a round temple at the centre and palaces either side in perspective; reusable patterns labelled",
 '<path class="w" d="M10 190 L160 110 L310 190" opacity=".4"/>'
 + '<ellipse class="a" cx="160" cy="110" rx="40" ry="10"/><path class="a" d="M120 110 V70 H200 V110"/><path class="a" d="M120 70 Q160 30 200 70"/>'
 + ''.join(f'<line class="a" x1="{130+14*i}" y1="74" x2="{130+14*i}" y2="108"/>' for i in range(6))
 + '<path class="w" d="M20 60 L90 80 L90 170 L20 190 Z M300 60 L230 80 L230 170 L300 190 Z"/>'
 + T(55, 50, "pattern", "c", 14, "middle") + T(265, 50, "pattern", "c", 14, "middle") + T(160, 26, "core pattern", "m", 14, "middle")),
 "A panel in Urbino shows a city no one lived in: an empty piazza laid out in perfect perspective, palaces receding in order on either side, a round temple at the centre. Nobody is sure who painted it. It's an architect's argument rather than a scene: a city built from a small set of proven forms, combined according to rules.",
 "The casebook is the ideal city of system design. Every design round, whether it's fraud, search, a feed, RAG or an agent, is assembled from a few proven forms: a retrieval funnel, a feature store, a human gate, a shadow launch, a monitoring loop. Learn the forms and the rules for combining them, and any new city can be drawn on the whiteboard.")

P["breadth"] = ("Netherlandish Proverbs", "Pieter Bruegel the Elder", "1559", "Gemäldegalerie, Berlin",
 svg("Sketch after Netherlandish Proverbs: a village crowded with many small scenes, each a different proverb, each numbered like a flashcard",
 '<path class="w" d="M20 80 l30 -24 l30 24 v60 h-60 z M240 70 l30 -24 l30 24 v70 h-60 z" opacity=".5"/>'
 + ''.join(fig((i*61)%280+20, 90+(i*37)%90, .5) for i in range(16))
 + ''.join(f'<circle class="a" cx="{(i*61)%280+28}" cy="{84+(i*37)%90}" r="7"/>' for i in range(0, 16, 2))
 + ''.join(T((i*61)%280+28, 88+(i*37)%90, str(i//2+1), "a", 10, "middle") for i in range(0, 16, 2))
 + T(160, 30, "a hundred small ideas, one picture", "m", 15, "middle")),
 "Bruegel packed roughly a hundred Flemish proverbs into one village. A man bangs his head against a brick wall, another fills in the well after the calf has drowned, someone casts roses before swine, a wife hangs a blue cloak on her husband. Each scene is tiny and complete; together they make a whole world of folk wisdom.",
 "The breadth deck is that village: dozens of small, complete ideas (calibration, leakage, attention, retrieval, drift), each answerable in a paragraph. Learn them as scenes you can point to, and when the interviewer fires a quick question, you'll know exactly which corner of the picture it comes from.")

P["walkthrough"] = ("The Night Watch", "Rembrandt van Rijn", "1642", "Rijksmuseum, Amsterdam",
 svg("Sketch after The Night Watch: a militia company stepping forward, the captain in black giving an order to the lieutenant in gold; roles labelled as a project story",
 ''.join(fig(x, y, .8) for x, y in [(30,90),(60,80),(250,84),(280,92),(300,80),(90,96),(220,96)])
 + fig(140, 80, 1.8, "w") + fig(185, 84, 1.7, "a")
 + '<path class="w" d="M150 118 l20 -6" />' + '<line class="w" x1="40" y1="70" x2="70" y2="20" opacity=".6"/><line class="w" x1="270" y1="70" x2="250" y2="16" opacity=".6"/>'
 + T(140, 160, "the decision", "w", 14, "middle") + T(190, 180, "your part in it", "a", 14, "middle")
 + T(160, 206, "problem › choice › trade-off › result", "m", 14, "middle")),
 "Rembrandt was commissioned to paint a militia company, a group portrait, and refused to line them up. Instead, Captain Frans Banninck Cocq, in black with a red sash, steps forward and gives an order to his lieutenant in gold, and the whole company comes to life around them: muskets loaded, a drum beaten, a flag raised. It's a portrait that tells a story with a clear lead.",
 "Your project walkthrough should be painted the same way. Not a lineup of tools, but a moment of action: the fund's problem, the decision you made, the trade-off you accepted, what broke and how you knew, the measured result. The team is all there, but the interviewer should see clearly which figure is you, and what you said when it mattered.")
