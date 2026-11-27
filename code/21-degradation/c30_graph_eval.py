# A knowledge graph as an answer key for RAG evaluation
from collections import defaultdict

# Triples extracted once from the source documents (by an LLM or rules), reviewed by experts.
KG = [("Optional Stopping Capital", "has_swap", "Swap SW-2026-17"),
      ("Swap SW-2026-17", "governed_by", "Goldman ISDA"),
      ("Goldman ISDA", "has_clause", "Section 5(b)(vi)"),
      ("Section 5(b)(vi)", "triggers_on", "a 25% NAV fall"),
      ("Section 5(b)(vi)", "unless", "cured within 3 business days"),
      ("Optional Stopping Capital", "regulated_by", "the FCA")]
out = defaultdict(list)
for s, p, o in KG:
    out[s].append((p, o))

def check(facts):
    """Fact precision: share of the answer's stated triples that exist in the graph."""
    ok = [c for c in facts if c in KG]
    return len(ok) / len(facts), [c for c in facts if c not in KG]

def multi_hop_questions(start, hops=2):
    """Walk graph paths to generate golden questions that need 2+ documents to answer."""
    qs = []
    for p1, mid in out[start]:
        for p2, end in out[mid]:
            qs.append((f"What does the {p1.replace('_', ' ')} target of {start} {p2.replace('_', ' ')}?", end))
    return qs

answer_facts = [("Section 5(b)(vi)", "triggers_on", "a 25% NAV fall"),       # extracted from the RAG answer
                 ("Section 5(b)(vi)", "unless", "cured within 10 business days")]  # the hallucinated number
precision, bad = check(answer_facts)
print(f"fact precision {precision:.0%}; unsupported: {bad}")
for q, a in multi_hop_questions("Swap SW-2026-17"):
    print("golden multi-hop:", q, "->", a)
