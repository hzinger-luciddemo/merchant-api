"""Order routes: read and write orders in PostgreSQL, authorize payment via the provider."""
import os

import httpx
from fastapi import APIRouter

router = APIRouter(tags=["orders"])
PAYMENT_URL = os.environ.get("PAYMENT_PROVIDER_URL", "https://api.payments.example.com")


@router.get("/orders")
def list_orders() -> list[dict]:
    return []  # query Orders DB (omitted in demo repo)


@router.post("/orders", status_code=201)
def create_order(order: dict) -> dict:
    # Flow 5: payment authorization via NAT to the Payment Provider
    httpx.post(f"{PAYMENT_URL}/v1/authorize", json={"token": order["payment_token"]}, timeout=5)
    return {"status": "created"}
