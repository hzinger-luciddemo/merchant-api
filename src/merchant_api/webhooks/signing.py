"""HMAC-SHA256 signing of webhook bodies."""
import hashlib
import hmac


def sign(secret: str, body: str) -> str:
    return hmac.new(secret.encode(), body.encode(), hashlib.sha256).hexdigest()
