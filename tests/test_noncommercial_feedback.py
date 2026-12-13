import hashlib

import pytest
from starlette.datastructures import Headers

from app.core.config import settings
from app.core.publication_access import (
    access_denied, approved_use, noncommercial_access_denied, publication_use,
)
from app.schemas.common import MetaInfo

KEY = "a" * 64
PROXY = "test-proxy-secret"
MESSAGE = (
    "The supplied CancerInfo API key could not authorize noncommercial access for this request. "
    "Verify your assigned key and subscriber account. Only commercially eligible content is available."
)


@pytest.mark.parametrize("key,subscriber,proxy,scope,warn", [
    (KEY, "account-a", PROXY, "NONCOMMERCIAL", False),
    (None, "account-a", PROXY, "COMMERCIAL", False),
    ("b" * 64, "account-a", PROXY, "COMMERCIAL", True),
    (KEY, "account-b", PROXY, "COMMERCIAL", True),
    (KEY, "account-a", None, "COMMERCIAL", True),
    (KEY, "account-a", "wrong", "COMMERCIAL", True),
    ("", "account-a", PROXY, "COMMERCIAL", True),
    (KEY + "," + KEY, "account-a", PROXY, "COMMERCIAL", True),
])
def test_publication_feedback(monkeypatch, key, subscriber, proxy, scope, warn):
    monkeypatch.setattr(settings, "NONCOMMERCIAL_SUBSCRIBER_KEYS",
                        {"account-a": hashlib.sha256(KEY.encode()).hexdigest()})
    monkeypatch.setattr(settings, "RAPIDAPI_PROXY_SECRET_SHA256",
                        hashlib.sha256(PROXY.encode()).hexdigest())
    headers = Headers({k: v for k, v in {
        "X-API-Key": key, "X-RapidAPI-User": subscriber,
        "X-RapidAPI-Proxy-Secret": proxy,
    }.items() if v is not None})
    use = approved_use(headers)
    assert use == scope
    token = publication_use.set(use)
    denied_token = noncommercial_access_denied.set(access_denied(headers, use))
    try:
        meta = MetaInfo(result_count=0).model_dump()
        assert meta["publication_use"] == scope
        assert meta["warnings"] == (
            [{"code": "NONCOMMERCIAL_ACCESS_DENIED", "message": MESSAGE}] if warn else []
        )
        assert KEY not in str(meta) and PROXY not in str(meta)
    finally:
        noncommercial_access_denied.reset(denied_token)
        publication_use.reset(token)
    assert MetaInfo(result_count=0).warnings == []


def test_duplicate_key_feedback():
    headers = Headers(raw=[(b"x-api-key", KEY.encode()), (b"x-api-key", KEY.encode())])
    assert approved_use(headers) == "COMMERCIAL"
    assert access_denied(headers, "COMMERCIAL")
