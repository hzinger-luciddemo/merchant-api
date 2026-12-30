"""HMAC signing for outbound webhook requests."""
import hashlib
import hmac


def sign_payload(payload: bytes, secret: str) -> str:
    """Return an HMAC-SHA256 signature for a webhook payload."""
    return hmac.new(secret.encode("utf-8"), payload, hashlib.sha256).hexdigest()
