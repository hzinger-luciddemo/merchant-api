"""SSRF protection: only public HTTPS destinations are allowed."""
import ipaddress
import socket
from urllib.parse import urlparse


def validate_destination(url: str) -> None:
    parsed = urlparse(url)
    if parsed.scheme != "https" or not parsed.hostname:
        raise ValueError("webhook url must be https")
    for info in socket.getaddrinfo(parsed.hostname, 443):
        ip = ipaddress.ip_address(info[4][0])
        if ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_reserved:
            raise ValueError("webhook destination resolves to a non-public address")
