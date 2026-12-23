"""Request-local use approval. Anonymous and unrecognized keys stay commercial."""
from contextvars import ContextVar
import hashlib
import hmac

from starlette.datastructures import Headers

from app.core.config import settings

publication_use = ContextVar("publication_use", default="COMMERCIAL")
noncommercial_access_denied = ContextVar("noncommercial_access_denied", default=False)

NONCOMMERCIAL_ACCESS_DENIED = "NONCOMMERCIAL_ACCESS_DENIED"
NONCOMMERCIAL_ACCESS_DENIED_MESSAGE = (
    "The supplied CancerInfo API key could not authorize noncommercial access for this request. "
    "Verify your assigned key and subscriber account. Only commercially eligible content is available."
)


def access_denied(headers: Headers, use: str) -> bool:
    """Only explicit key attempts receive generic feedback, including malformed headers."""
    return use == "COMMERCIAL" and bool(headers.getlist("X-API-Key"))


def _single_header(headers: Headers, name: str) -> str:
    values = headers.getlist(name)
    if len(values) != 1 or "," in values[0]:
        return ""
    return values[0]


def approved_use(headers: Headers) -> str:
    key = _single_header(headers, "X-API-Key")
    proxy_secret = _single_header(headers, "X-RapidAPI-Proxy-Secret")
    if len(key) < 32 or not proxy_secret or not settings.RAPIDAPI_PROXY_SECRET_SHA256:
        return "COMMERCIAL"
    proxy_digest = hashlib.sha256(proxy_secret.encode()).hexdigest()
    if not hmac.compare_digest(proxy_digest, settings.RAPIDAPI_PROXY_SECRET_SHA256):
        return "COMMERCIAL"

    subscriber = _single_header(headers, "X-RapidAPI-User")
    expected = settings.NONCOMMERCIAL_SUBSCRIBER_KEYS.get(subscriber)
    if expected and hmac.compare_digest(hashlib.sha256(key.encode()).hexdigest(), expected):
        return "NONCOMMERCIAL"
    return "COMMERCIAL"
