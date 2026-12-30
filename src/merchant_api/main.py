"""Merchant API entry point."""
from fastapi import Depends, FastAPI

from merchant_api.auth import require_token
from merchant_api.orders import router as orders_router

app = FastAPI(title="Merchant API", version="1.5.0", dependencies=[Depends(require_token)])
app.include_router(orders_router, prefix="/v1")


@app.get("/healthz", include_in_schema=False)
def healthz() -> dict:
    return {"status": "ok"}
