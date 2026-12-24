"""HUMANKEY local protocol sketch.

This is an educational demonstration, not a production authenticator.
It uses HMAC-SHA256 from Python's standard library to show nonce binding
and replay rejection. The human puzzle is deliberately not treated as
cryptographic key material.
"""
from __future__ import annotations

import hashlib
import hmac
import secrets
from dataclasses import dataclass


@dataclass(frozen=True)
class Challenge:
    nonce: str
    account: str
    version: int = 1


class LocalVerifier:
    """Toy verifier holding a random test key and tracking used nonces."""

    def __init__(self, key: bytes | None = None) -> None:
        self._key = key or secrets.token_bytes(32)
        self._used_nonces: set[str] = set()

    def issue(self, account: str) -> Challenge:
        if not account:
            raise ValueError("account must not be empty")
        return Challenge(nonce=secrets.token_hex(32), account=account)

    def expected_response(self, challenge: Challenge) -> str:
        message = self._message(challenge)
        return hmac.new(self._key, message, hashlib.sha256).hexdigest()

    def verify(self, challenge: Challenge, response: str) -> bool:
        if challenge.version != 1 or challenge.nonce in self._used_nonces:
            return False
        expected = self.expected_response(challenge)
        if not hmac.compare_digest(expected, response):
            return False
        self._used_nonces.add(challenge.nonce)
        return True

    @staticmethod
    def _message(challenge: Challenge) -> bytes:
        return (
            f"HUMANKEY-DEMO|v{challenge.version}|"
            f"{challenge.account}|{challenge.nonce}"
        ).encode("utf-8")


def main() -> None:
    verifier = LocalVerifier()
    challenge = verifier.issue("synthetic-user")
    response = verifier.expected_response(challenge)

    print("HUMANKEY local protocol sketch")
    print("Challenge issued:", challenge.nonce[:12] + "...")
    print("First verification:", verifier.verify(challenge, response))
    print("Replay verification:", verifier.verify(challenge, response))
    print("WARNING: demo only; do not use for real authentication.")


if __name__ == "__main__":
    main()
