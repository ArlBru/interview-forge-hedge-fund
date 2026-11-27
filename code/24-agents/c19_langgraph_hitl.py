# LangGraph: an agent that pauses for a human, survives the wait, then resumes
from typing import TypedDict
from langgraph.checkpoint.memory import InMemorySaver   # Postgres/Redis saver in production
from langgraph.graph import END, START, StateGraph
from langgraph.types import Command, interrupt

class State(TypedDict):
    idea_id: str
    notional: float
    risk: float
    decision: str

def assess(state: State):
    risk = 0.9 if state["notional"] > 5_000_000 else 0.2          # the model / LLM call goes here
    return {"risk": risk}

def route(state: State):
    return "human_review" if state["risk"] > 0.7 else "act"

def human_review(state: State):
    # Execution stops HERE. State is checkpointed; the payload goes to your review UI.
    verdict = interrupt({"idea_id": state["idea_id"], "risk": state["risk"],
                         "question": "Approve and send this order?"})
    return {"decision": "send" if verdict["approve"] else "drop"}

def act(state: State):
    return {"decision": state.get("decision") or "send"}       # side effects AFTER approval

g = StateGraph(State)
g.add_node("assess", assess); g.add_node("human_review", human_review); g.add_node("act", act)
g.add_edge(START, "assess")
g.add_conditional_edges("assess", route, ["human_review", "act"])
g.add_edge("human_review", "act"); g.add_edge("act", END)
app = g.compile(checkpointer=InMemorySaver())

cfg = {"configurable": {"thread_id": "IDEA-00042"}}            # one thread per case
paused = app.invoke({"idea_id": "IDEA-00042", "notional": 8_200_000}, cfg)
print("paused for:", paused["__interrupt__"][0].value)
print("next node:", app.get_state(cfg).next)

# ... hours later, from another process, after the PM and the risk desk click "Approve" ...
done = app.invoke(Command(resume={"approve": True}), cfg)
print("decision:", done["decision"])
print("small order:", app.invoke({"idea_id": "IDEA-7", "notional": 90_000},
                                      {"configurable": {"thread_id": "IDEA-7"}})["decision"])
