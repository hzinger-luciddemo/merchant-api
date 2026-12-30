"""SSRF defenses for partner webhook targets."""
import ipaddress
import socket
from urllib.parse import urlparse


def validate_target_url(raw_url: str) -> str:
    """Validate that a webhook target is public HTTPS and return the URL."""
    parsed = urlparse(raw_url)
    if parsed.scheme != "https" or not parsed.hostname:
        raise ValueError("Webhook target must use HTTPS")
    if parsed.username or parsed.password:
        raise ValueError("Webhook target must not contain credentials")
    if parsed.port not in (None, 443):
        raise ValueError("Webhook target must use port 443")

    for address in _resolve_addresses(parsed.hostname):
        ip = ipaddress.ip_address(address)
        if not ip.is_global:
            raise ValueError("Webhook target must resolve to a public address")
    return raw_url


def _resolve_addresses(hostname: str) -> set[str]:
    try:
        return {item[4][0] for item in socket.getaddrinfo(hostname, 443, type=socket.SOCK_STREAM)}
    except socket.gaierror as exc:
        raise ValueError("Webhook target hostname cannot be resolved") from exc
