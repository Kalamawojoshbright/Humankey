"""HUMANKEY Experiment 001: black-box protocol attacker.

Uses only synthetic accounts and the local demo verifier. The attacker receives
one captured challenge/response pair, but never reads the verifier's secret.
This evaluates the demo protocol only; it does not evaluate human-puzzle entropy.
"""
from __future__ import annotations

import secrets
from dataclasses import replace

from prototype.demo import LocalVerifier


def run() -> int:
    verifier = LocalVerifier()
    account = "synthetic-user"

    # Simulate one legitimate session that an observer records.
    captured_challenge = verifier.issue(account)
    captured_response = verifier.expected_response(captured_challenge)

    checks: list[tuple[str, bool]] = []

    # A legitimate response is accepted once; replaying it must fail.
    first_accept = verifier.verify(captured_challenge, captured_response)
    replay_rejected = not verifier.verify(captured_challenge, captured_response)
    checks.append(("captured response accepted once", first_accept))
    checks.append(("same-session replay rejected", replay_rejected))

    # A captured response must not authenticate a different fresh challenge.
    fresh = verifier.issue(account)
    checks.append((
        "captured response rejected for fresh challenge",
        not verifier.verify(fresh, captured_response),
    ))

    # Altering fields bound into the authenticated message must invalidate it.
    account_challenge = verifier.issue(account)
    checks.append((
        "account substitution rejected",
        not verifier.verify(replace(account_challenge, account="other-user"), captured_response),
    ))

    nonce_challenge = verifier.issue(account)
    checks.append((
        "nonce substitution rejected",
        not verifier.verify(replace(nonce_challenge, nonce=secrets.token_hex(32)), captured_response),
    ))

    version_challenge = verifier.issue(account)
    checks.append((
        "unsupported/downgraded version rejected",
        not verifier.verify(replace(version_challenge, version=0), captured_response),
    ))

    for label, passed in checks:
        print(f'{"PASS" if passed else "FAIL"}  {label}')

    failures = sum(not passed for _, passed in checks)
    print(f"\nResult: {len(checks) - failures}/{len(checks)} checks passed")
    print("Scope: local HMAC/nonce protocol sketch only; not a security proof.")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(run())
