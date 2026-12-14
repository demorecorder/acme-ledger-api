# Acme Ledger API....

Internal FastAPI service for sandbox ledger summaries and entry validation (`billing-platform@example.internal`).

## Endpoints

- `GET /health`
- `GET /api/v1/ledger/summary`
- `POST /api/v1/ledger/entries`

## Local Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest -v
```
