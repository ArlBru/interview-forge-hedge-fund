# Chapter 22: tabular Q-learning for optimal execution. Sell 10 blocks in 5 intervals.
# Trade fast -> market impact (Scylla). Trade slow -> price risk while you wait (Charybdis).
import numpy as np
rng = np.random.default_rng(9)
BLOCKS, STEPS = 10, 5                      # state = (blocks left, intervals left)
IMPACT, RISK, SIGMA = 0.04, 0.03, 0.3      # temporary impact per block², risk aversion, price noise

def step(inv, t, sell):                    # the ENVIRONMENT: a toy market simulator
    sell = min(sell, inv)
    if t == 1: sell = inv                  # deadline: whatever is left goes at once
    left = inv - sell
    shortfall = IMPACT * sell ** 2         # impact grows with the size of the slice
    shortfall += RISK * left ** 2 * SIGMA ** 2 + rng.normal(0, 0.02) * left   # risk of holding
    return left, t - 1, -shortfall, t - 1 == 0      # REWARD = minus implementation shortfall

Q = np.zeros((BLOCKS + 1, STEPS + 1, BLOCKS + 1))  # Q[inventory, time left, blocks to sell]
alpha, gamma, eps = 0.1, 1.0, 0.2
for episode in range(40_000):              # the AGENT learns from consequences
    inv, t, done = BLOCKS, STEPS, False
    while not done:
        acts = np.arange(inv + 1)
        a = int(rng.choice(acts)) if rng.random() < eps else int(acts[np.argmax(Q[inv, t, :inv + 1])])
        inv2, t2, r, done = step(inv, t, a)
        target = r if done else r + gamma * Q[inv2, t2, :inv2 + 1].max()   # Bellman target
        Q[inv, t, a] += alpha * (target - Q[inv, t, a])                     # TD update
        inv, t = inv2, t2

def schedule(policy):                      # the learned POLICY, rolled out without noise
    inv, out = BLOCKS, []
    for t in range(STEPS, 0, -1):
        s = inv if t == 1 else policy(inv, t); out.append(s); inv -= s
    return out
def cost(sched):
    inv, c = BLOCKS, 0.0
    for s in sched: inv -= s; c += IMPACT * s ** 2 + RISK * inv ** 2 * SIGMA ** 2
    return c
learned = schedule(lambda inv, t: int(np.argmax(Q[inv, t, :inv + 1])))
for name, sch in [("dump at once", [10, 0, 0, 0, 0]), ("TWAP (even)", [2, 2, 2, 2, 2]), ("Q-learning", learned)]:
    print(f"{name:<13} blocks per interval {sch}   expected shortfall {cost(sch):.3f}")
