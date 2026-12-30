"""Validates Auth0-issued merchant tokens (JWKS fetched over HTTPS, EG-2)."""
import jwt
from fastapi import Header, HTTPException

JWKS_URL = "https://acme.us.auth0.com/.well-known/jwks.json"
_jwks = jwt.PyJWKClient(JWKS_URL)


def require_token(authorization: str = Header(...)) -> dict:
    token = authorization.removeprefix("Bearer ")
    try:
        key = _jwks.get_signing_key_from_jwt(token).key
        return jwt.decode(token, key, algorithms=["RS256"], audience="merchant-api")
    except jwt.PyJWTError as exc:
        raise HTTPException(status_code=401, detail="invalid token") from exc
