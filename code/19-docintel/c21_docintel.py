# Document intelligence: schema-first extraction where every field carries its evidence
import json
from pydantic import BaseModel, Field, ValidationError, field_validator

class Evidence(BaseModel):
    page: int = Field(ge=1)
    quote: str = Field(min_length=3)          # verbatim span from the page

class IsdaFields(BaseModel):
    agreement_id: str = Field(pattern=r"^ISDA-\d{5}$")
    counterparty: str
    nav_trigger_pct: float = Field(ge=0, le=100)
    evidence: dict[str, Evidence]             # one Evidence per extracted field

    @field_validator("counterparty")
    @classmethod
    def known_counterparty(cls, v):
        if v not in {"Goldman Sachs", "Morgan Stanley", "JPMorgan", "Barclays"}:
            raise ValueError(f"unknown counterparty {v!r}")
        return v

def validate(llm_json: str, pages: dict[int, str]):
    """Parse, type-check, then prove each quote exists on the cited page."""
    try:
        rec = IsdaFields.model_validate_json(llm_json)
    except ValidationError as e:
        return None, [err["msg"] for err in e.errors()]           # -> retry with the errors
    missing = [f for f, ev in rec.evidence.items() if ev.quote not in pages.get(ev.page, "")]
    return (rec, []) if not missing else (None, [f"unsupported: {m}" for m in missing])

pages = {1: "| ISDA-00007 | Morgan Stanley | NAV decline trigger | 25.0% in one month |"}
good = {"agreement_id": "ISDA-00007", "counterparty": "Morgan Stanley", "nav_trigger_pct": 25.0,
        "evidence": {"nav_trigger_pct": {"page": 1, "quote": "25.0%"}, "counterparty": {"page": 1, "quote": "Morgan Stanley"}}}
bad = {**good, "nav_trigger_pct": 35.0, "evidence": {"nav_trigger_pct": {"page": 1, "quote": "35.0%"}}}
print(validate(json.dumps(good), pages)[0])
print(validate(json.dumps(bad), pages)[1])            # hallucinated number caught -> human queue
print(validate(json.dumps({**good, "counterparty": "Lehman Brothers"}), pages)[1])
