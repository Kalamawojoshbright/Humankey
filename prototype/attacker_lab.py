"""HUMANKEY Experiment 001: black-box protocol attacker.

Synthetic local-only test. The attacker sees challenge/response pairs but never
receives the verifier secret. This evaluates protocol binding, not human-puzzle
entropy or production security.
"""
from __future__ import annotations

import secrets
from dataclasses import replace

from prototype.demo import LocalVerifier


def run() -> int:
    verifier = LocalVerifier()
    account = "synthetic-user"
    checks: list[tuple[str, bool]] = []

    # A valid response is accepted once; exact replay must fail.
    challenge = verifier.issue(account)
    response = verifier.expected_response(challenge)
    checks.append(("valid response accepted once", verifier.verify(challenge, response)))
    checks.append(("exact replay rejected", not verifier.verify(challenge, response)))

    # Each mutation is tested against a response for that exact original challenge.
    original = verifier.issue(account)
    original_response = verifier.expected_response(original)
    altered_account = replace(original, account="other-synthetic-user")
    checks.append(("account-field modification rejected",
                   not verifier.verify(altered_account, original_response)))

    original = verifier.issue(account)
    original_response = verifier.expected_response(original)
    altered_nonce = replace(original, nonce=secrets.token_hex(32))
    checks.append(("nonce modification rejected",
                   not verifier.verify(altered_nonce, original_response)))

    original = verifier.issue(account)
    original_response = verifier.expected_response(original)
    altered_version = replace(original, version=2)
    checks.append(("unsupported version rejected",
                   not verifier.verify(altered_version, original_response)))

    original = verifier.issue(account)
    original_response = verifier.expected_response(original)
    fresh = verifier.issue(account)
    checks.append(("captured response rejected on fresh challenge",
                   not verifier.verify(fresh, original_response)))

    for label, passed in checks:
        print(f'{"PASS" if passed else "FAIL"}  {label}')
    failures = sum(not passed for _, passed in checks)
    print(f"\nResult: {len(checks) - failures}/{len(checks)} checks passed")
    print("Scope: local HMAC/nonce demo only; not a security proof.")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(run())
