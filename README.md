# AIOps Log & Error Anomaly Triage Engine (AIOps Mini-Engine)

A lightweight log triage and incident matching API built with Python, `scikit-learn` (TF-IDF + cosine similarity), `FastAPI`, and `pytest`. It filters out normal traffic, matches error logs against known runbooks with grounded remediation steps, and flags novel incidents as `UNKNOWN_ANOMALY`.

സെർവർ ലോഗുകളോ (server logs) ആപ്ലിക്കേഷൻ എററുകളോ വരുമ്പോൾ, അവയെ സാധാരണ ലോഗുകളിൽ നിന്ന് വേർതിരിച്ച് (anomaly detection), പഴയ സമാന എററുകളുമായി മാച്ച് ചെയ്ത് പരിഹാരം നിർദ്ദേശിക്കുന്ന സിസ്റ്റം.
## Project Structure

```text
aiops-log-triage/
├── data/
│   ├── runbooks.json       # Known incident patterns and remediation playbooks
│   └── eval_logs.json      # Evaluation dataset (normal, known incidents, unknown anomalies, invalid)
├── src/
│   ├── __init__.py
│   ├── log_triage.py       # Error signal filtering, TF-IDF matching, and fallback logic
│   ├── evaluate.py         # Offline evaluation runner tracking pass rate and latency
│   └── app.py              # FastAPI REST service exposing /health and /triage-log
├── tests/
│   └── test_log_triage.py  # Unit and API endpoint tests using pytest
└── README.md
```

## Setup & Usage

1. Install dependencies:
   ```bash
   pip install fastapi uvicorn scikit-learn pytest httpx
   ```

2. Run offline evaluation:
   ```bash
   cd src
   python evaluate.py
   ```

3. Run unit and API tests:
   ```bash
   pytest
   ```

4. Start the FastAPI server:
   ```bash
   python -m uvicorn src.app:app --reload
   ```