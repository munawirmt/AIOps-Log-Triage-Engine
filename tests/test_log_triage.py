from fastapi.testclient import TestClient
from src.log_triage import triage_log
from src.app import app

client = TestClient(app)

SAMPLE_RUNBOOKS = [
    {
        "incident_id": "INC-201",
        "service": "auth-service",
        "pattern": "ConnectionError Redis timeout while validating session token on port 6379",
        "severity": "HIGH",
        "remediation": "Check Redis cluster health and restart auth-worker pool.",
    }
]


def test_normal_log_line():
    res = triage_log("2026-12-04 10:00:00 INFO [health] GET /health 200 OK", SAMPLE_RUNBOOKS)
    assert res["status"] == "NORMAL"
    assert res["incident_id"] is None


def test_known_incident_match():
    res = triage_log(
        "ERROR [auth-service] Redis timeout validating session token port 6379",
        SAMPLE_RUNBOOKS,
    )
    assert res["status"] == "KNOWN_INCIDENT"
    assert res["incident_id"] == "INC-201"


def test_unknown_anomaly_fallback():
    res = triage_log(
        "CRITICAL [gpu-worker] CUDA out of memory allocating tensor buffer",
        SAMPLE_RUNBOOKS,
    )
    assert res["status"] == "UNKNOWN_ANOMALY"
    assert res["incident_id"] is None


def test_triage_log_api_endpoint():
    response = client.post(
        "/triage-log",
        json={
            "log_line": "ERROR [auth-service] ConnectionError Redis timeout on port 6379"
        },
    )
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "KNOWN_INCIDENT"
    assert data["incident_id"] == "INC-201"