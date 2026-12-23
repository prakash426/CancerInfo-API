#!/usr/bin/env python3
"""CancerInfo API production H013 pilot acceptance. No credentials stored.

Validates only the 16 activated H012 records (2 ovarian, 14 liver). All 16
are DERIVED_SUMMARY records approved for both scopes, so every scenario
below must return exactly those 16 IDs: default commercial, Account A
noncommercial, and mismatched-key commercial fallback. Run interactively;
keys are entered without echo and never stored or printed.
"""
from __future__ import annotations
import argparse
import getpass
import json
import sys
import urllib.error
import urllib.parse
import urllib.request

GATEWAY = "https://cancerinfo-api.p.rapidapi.com"
HOST = "cancerinfo-api.p.rapidapi.com"
H013_IDS = (
    'addb3521-0e76-4247-a55f-090b5a066e3b', '38e268be-ba64-48fa-aa3e-445e5a11bfc1',
    'e80acc9d-69f3-4dd9-b494-92b3dd66b2a9', '4187aff2-6244-44ea-ad94-186aacf6bd23',
    '61070fa6-e9b1-4978-b142-aec97bf46121', '60b86091-1abf-4eda-a4d9-6786dc176092',
    'a1cbd253-3db0-43a9-9279-8aada43b706a', '7036007e-a409-4b9e-8e2a-ff307c1a6caf',
    'd8f267b9-bdef-4d32-869b-0a2369d79304', 'd6e30106-c4f4-4307-b1c5-b116e22fea6e',
    '2637b5e3-8460-4c44-b3b7-97a77ea0e2ae', '78f5a648-5c64-4b62-b647-f22264336c05',
    'a7bb3b66-b28c-4180-bb78-e00da5315d0d', '8a6e0982-7399-443d-bc00-3a867e529f1d',
    '4392e5c3-3e83-4841-a046-e006f93268a7', '519d8390-77ec-4d3b-ac5f-ee79b7c3ac30',
)


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None  # Never forward credentials to a redirect destination.


def verify(label, rapid_key, cancer_key, use):
    headers = {"X-RapidAPI-Key": rapid_key, "X-RapidAPI-Host": HOST}
    if cancer_key is not None:
        headers["X-API-Key"] = cancer_key
    query = urllib.parse.urlencode({"ids": ",".join(sorted(H013_IDS))})
    opener = urllib.request.build_opener(NoRedirect())
    try:
        request = urllib.request.Request(f"{GATEWAY}/v1/facts?{query}", headers=headers)
        with opener.open(request, timeout=45) as response:
            status = response.status
            seen_use = response.headers.get("X-Publication-Use")
            payload = json.load(response)
            received = {row["record"]["id"] for row in payload["data"]}
            warnings = {w.get("code") for w in payload.get("meta", {}).get("warnings", [])
                        if isinstance(w, dict)}
    except urllib.error.HTTPError as exc:
        print(f"FAIL {label}: HTTP {exc.code}; no credentials or response body printed.", flush=True)
        return False
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"FAIL {label}: {type(exc).__name__}; no credentials or response body printed.", flush=True)
        return False
    expected = set(H013_IDS)
    passed = (status == 200 and seen_use == use and received == expected)
    if label == "cross_subscriber":
        passed = passed and "NONCOMMERCIAL_ACCESS_DENIED" in warnings
    if label in ("default", "approved"):
        passed = passed and "NONCOMMERCIAL_ACCESS_DENIED" not in warnings
    print(json.dumps({"test": label, "status": "PASS" if passed else "FAIL",
                      "http": status, "publication_use": seen_use,
                      "H013": len(received & expected),
                      "missing": len(expected - received),
                      "unexpected": len(received - expected),
                      "warnings": sorted(x for x in warnings if isinstance(x, str))}), flush=True)
    return passed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()
    if not sys.stdin.isatty():
        parser.error("Run in an interactive terminal to enter keys without echo.")
    print("This validates the ACTIVATED production batch. Confirm the private RapidAPI "
          "listing points to the service using the production branch before continuing.")
    if input("Confirm target is the confirmed production service (type PRODUCTION): ").strip() != "PRODUCTION":
        return 2
    a = getpass.getpass("Account A RapidAPI key: ").strip()
    ci = getpass.getpass("Account A assigned CancerInfo key (original, NOT hash): ").strip()
    b = getpass.getpass("Account B RapidAPI key (different subscriber; Enter to skip): ").strip()
    if not a or not ci:
        print("Account A's two keys are required. Nothing sent.")
        return 2
    if b and b == a:
        print("Account B key must differ from Account A. Nothing sent.")
        return 2
    print("Checking the 16 H013 IDs in each test", flush=True)
    results = [verify("default", a, None, "COMMERCIAL"),
               verify("invalid_key", a, "synthetic-invalid-launch-test-key-not-a-real-secret", "COMMERCIAL"),
               verify("approved", a, ci, "NONCOMMERCIAL")]
    if b:
        results.append(verify("cross_subscriber", b, ci, "COMMERCIAL"))
    else:
        print("SKIPPED cross-subscriber negative test: account B key not supplied.", flush=True)
    print("OVERALL: " + ("PASS" if all(results) and b else "PASS (cross-subscriber not tested)" if all(results) else "FAIL"), flush=True)
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
