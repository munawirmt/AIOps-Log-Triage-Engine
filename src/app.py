import json
import logging
from pathlib import Path
from typing import Any
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from src.log_triage import triage_log

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)
logger = logging.getLogger("aiops_log_triage")

app = FastAPI(title="AIOps Log & Anomaly Triage API", version="1.0.0")

RUNBOOKS_PATH = Path(__file__).resolve().parent.parent / "data" / "runbooks.json"


class LogTriageRequest(BaseModel):
    log_line: str = Field(
        ...,
        examples=[
            "2026-12-04 10:02:45 ERROR [auth-service] ConnectionError: Redis timeout port 6379"
        ],
    )


def _load_runbooks() -> list[dict[str, Any]]:
    if not RUNBOOKS_PATH.exists():
        raise HTTPException(status_code=500, detail="runbooks.json not found")
    with RUNBOOKS_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)


@app.get("/")
def root() -> dict[str, str]:
    return {
        "service": "AIOps Log & Anomaly Triage API",
        "docs": "/docs",
        "health": "/health",
        "triage_endpoint": "/triage-log",
    }


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/triage-log")
def triage_log_endpoint(payload: LogTriageRequest) -> dict[str, Any]:
    runbooks = _load_runbooks()
    result = triage_log(payload.log_line, runbooks)
    logger.info(
        "status=%s | incident_id=%s | confidence=%s",
        result["status"],
        result["incident_id"],
        result["confidence"],
    )
    return result