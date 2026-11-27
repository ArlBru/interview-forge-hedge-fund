# Prompting techniques as code: few-shot + structured output, then self-consistency voting
import json, random
from collections import Counter

EXAMPLES = [("We are raising full-year guidance on strong demand.", "hawkish"),
            ("We remain comfortable with the range, broadly speaking.", "evasive"),
            ("Margins will be below our prior expectations.", "negative")]

def few_shot_prompt(note, cot=False):
    parts = ["SYSTEM: You classify earnings-call sentences. Reply as JSON: "
             '{"tone": one of [hawkish, evasive, negative, neutral, other], "reason": short string}']
    for text, label in EXAMPLES:                                   # few-shot: show, don't tell
        parts.append(f"NOTE: {text}\nJSON: {json.dumps({'tone': label, 'reason': '...'})}")
    if cot:                                                        # chain-of-thought instruction
        parts.append("Think step by step about the tone before choosing.")
    parts.append(f"NOTE: {note}\nJSON:")
    return "\n\n".join(parts)

def self_consistency(sample, prompt, n=7):
    """Sample n reasoning paths at temperature > 0, majority-vote the final answers."""
    votes = Counter(json.loads(sample(prompt))["tone"] for _ in range(n))
    answer, count = votes.most_common(1)[0]
    return answer, count / n, dict(votes)                         # agreement doubles as confidence

random.seed(28)
def fake_llm(prompt):                                              # stand-in for a T > 0 model call
    return json.dumps({"tone": random.choices(["evasive", "negative"], [0.7, 0.3])[0], "reason": "..."})

p = few_shot_prompt("We are not going to get into the quarter-to-date trends.", cot=True)
print(p.splitlines()[0][:72] + " ...")
print("prompt has", p.count("NOTE:"), "notes (3 examples + 1 query)")
print("self-consistency:", self_consistency(fake_llm, p))
