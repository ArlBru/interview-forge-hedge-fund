# A production-shaped model service: typed I/O, load once, health, version, metrics, logs
import logging, time, uuid
from contextlib import asynccontextmanager
import numpy as np
from fastapi import FastAPI, Request
from pydantic import BaseModel, Field

log = logging.getLogger("gaprisk")
MODEL_VERSION = "gaprisk-lgbm-2026-11-01"
STATE, METRICS = {}, {"requests": 0, "errors": 0, "latency_ms": []}

class Position(BaseModel):
    market_cap: float = Field(gt=0)
    implied_vol: float = Field(ge=0)
    guidance_cuts: int = Field(ge=0)

class Score(BaseModel):
    risk: float
    model_version: str
    request_id: str

@asynccontextmanager
async def lifespan(app):
    # Load ONCE at startup, never per request (joblib.load / lgb.Booster(model_file=...))
    STATE["model"] = lambda X: 1 / (1 + np.exp(-(-5 + 0.0004 * X[:, 1] ** 2 + 0.5 * X[:, 2])))
    yield
    STATE.clear()

app = FastAPI(title="Gap-risk scoring", lifespan=lifespan)

@app.middleware("http")
async def timing(request: Request, call_next):
    t = time.perf_counter()
    response = await call_next(request)
    METRICS["requests"] += 1
    METRICS["errors"] += response.status_code >= 500
    METRICS["latency_ms"].append((time.perf_counter() - t) * 1000)
    return response

@app.get("/health")
def health():                                    # liveness/readiness probe for Docker/K8s
    return {"status": "ok" if "model" in STATE else "loading", "model_version": MODEL_VERSION}

@app.post("/predict", response_model=Score)
def predict(pos: Position):                       # sync def: FastAPI runs it in a thread pool
    X = np.array([[pos.market_cap, pos.implied_vol, pos.guidance_cuts]])
    risk = float(STATE["model"](X)[0])
    rid = str(uuid.uuid4())
    log.info({"request_id": rid, "features": pos.model_dump(), "risk": risk,
              "model_version": MODEL_VERSION})   # inputs + outputs logged -> drift monitoring
    return Score(risk=round(risk, 4), model_version=MODEL_VERSION, request_id=rid)

@app.get("/metrics")
def metrics():                                   # in production: prometheus_client
    lat = np.array(METRICS["latency_ms"] or [0])
    return {"requests": METRICS["requests"], "errors": METRICS["errors"],
            "p50_ms": float(np.percentile(lat, 50)), "p99_ms": float(np.percentile(lat, 99))}

if __name__ == "__main__":                       # run: uvicorn c23_fastapi_app:app --port 8000
    from fastapi.testclient import TestClient
    with TestClient(app) as client:
        print(client.get("/health").json())
        print(client.post("/predict", json={"market_cap": 12000, "implied_vol": 90, "guidance_cuts": 2}).json()["risk"])
        print("bad input ->", client.post("/predict", json={"market_cap": -5, "implied_vol": 1, "guidance_cuts": 0}).status_code)
        print({k: v for k, v in client.get("/metrics").json().items() if k in ("requests", "errors")})
