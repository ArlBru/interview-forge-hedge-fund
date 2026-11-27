# Agent security without LLM guardrails: taint tracking + a deterministic policy gate
from dataclasses import dataclass

@dataclass(frozen=True)
class Val:
    value: object
    source: str            # "user", "system", or "retrieved:<doc>" -> untrusted

    @property
    def tainted(self): return self.source.startswith("retrieved")

POLICY = {  # per tool: which arguments must NOT come from untrusted text, and entitlement checks
    "send_order": {"trusted_args": {"ticker", "quantity"}, "max_amount": 5_000},
    "search_filings": {"trusted_args": set()},
}

def gate(tool, args: dict, user):
    rule = POLICY.get(tool)
    if rule is None: return False, f"{tool} is not an allowed tool"
    for name in rule["trusted_args"]:
        if args[name].tainted:                                        # data flow, not model judgement
            return False, f"{name} came from {args[name].source}: needs human confirmation"
    if tool == "send_order":
        if args["ticker"].value not in user["approved_tickers"]:
            return False, "ticker not on the pod's approved list"
        if args["quantity"].value > rule["max_amount"]:
            return False, "quantity above this pod's limit"
    return True, "ok"

user = {"id": "pm-17", "approved_tickers": {"MSFT"}}
# The LLM read a poisoned PDF and proposes paying an account it found inside the document:
proposal = {"ticker": Val("ACME", "retrieved:press_release.html"),
            "quantity": Val(4_800, "system")}
print(gate("send_order", proposal, user))
proposal_ok = {"ticker": Val("MSFT", "system"), "quantity": Val(1_200, "system")}
print(gate("send_order", proposal_ok, user))
print(gate("wire_funds", {}, user))
