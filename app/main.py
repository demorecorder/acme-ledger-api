from datetime import datetime, timezone
from typing import List
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Acme Ledger API", version="1.0.0")


class LedgerEntryIn(BaseModel):
    account_id: str = Field(..., min_length=3, max_length=64)
    amount_cents: int = Field(..., gt=0)
    currency: str = Field(default="USD", pattern="^[A-Z]{3}$")


class LedgerEntryOut(LedgerEntryIn):
    id: str
    recorded_at: str


_LEDGER_ENTRIES: List[LedgerEntryOut] = [
    LedgerEntryOut(
        id="ldg-001",
        account_id="acct-sandbox-100",
        amount_cents=12500,
        currency="USD",
        recorded_at="2026-11-01T09:00:00Z",
    ),
    LedgerEntryOut(
        id="ldg-002",
        account_id="acct-sandbox-200",
        amount_cents=48900,
        currency="USD",
        recorded_at="2026-11-02T14:30:00Z",
    ),
]


@app.get("/health")
def health() -> dict:
    return {
        "status": "ok",
        "service": "acme-ledger-api",
        "version": app.version,
    }


@app.get("/api/v1/ledger/summary")
def ledger_summary() -> dict:
    total_cents = sum(item.amount_cents for item in _LEDGER_ENTRIES)
    return {
        "tenant": "acme-sandbox.example.internal",
        "entry_count": len(_LEDGER_ENTRIES),
        "total_amount_cents": total_cents,
        "currency": "USD",
    }


@app.post("/api/v1/ledger/entries", status_code=201)
def create_entry(payload: LedgerEntryIn) -> LedgerEntryOut:
    if payload.amount_cents > 10_000_000:
        raise HTTPException(status_code=422, detail="Entry exceeds single-transaction cap")
    entry = LedgerEntryOut(
        id=f"ldg-{len(_LEDGER_ENTRIES) + 1:03d}",
        account_id=payload.account_id,
        amount_cents=payload.amount_cents,
        currency=payload.currency,
        recorded_at=datetime.now(timezone.utc).isoformat(),
    )
    _LEDGER_ENTRIES.append(entry)
    return entry
