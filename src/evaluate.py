import json
import time
from pathlib import Path
from log_triage import triage_log

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def run_evaluation() -> None:
    with (DATA_DIR / "runbooks.json").open("r", encoding="utf-8") as f:
        runbooks = json.load(f)

    with (DATA_DIR / "eval_logs.json").open("r", encoding="utf-8") as f:
        eval_logs = json.load(f)

    passed = 0
    total = len(eval_logs)
    total_ms = 0.0

    print("=== AIOPS LOG ANOMALY TRIAGE EVALUATION ===\n")

    for item in eval_logs:
        start = time.perf_counter()
        result = triage_log(item["log_line"], runbooks)
        elapsed_ms = (time.perf_counter() - start) * 1000
        total_ms += elapsed_ms

        is_pass = (
            result["status"] == item["expected_status"]
            and result["incident_id"] == item["expected_incident_id"]
        )
        if is_pass:
            passed += 1

        tag = "PASS" if is_pass else "FAIL"
        print(f"[{tag}] {item['id']} | {elapsed_ms:.2f} ms")
        print(f"   Expected : status={item['expected_status']}, incident_id={item['expected_incident_id']}")
        print(f"   Actual   : status={result['status']}, incident_id={result['incident_id']} (conf={result['confidence']})")
        print(f"   Action   : {result['remediation']}\n")

    print("===========================================")
    print(f"Pass Rate   : {passed}/{total}")
    print(f"Avg Latency : {total_ms / max(1, total):.2f} ms")


if __name__ == "__main__":
    run_evaluation()