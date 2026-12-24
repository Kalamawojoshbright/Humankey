import unittest
from dataclasses import replace
import secrets

from prototype.demo import LocalVerifier


class ProtocolBindingTests(unittest.TestCase):
    def setUp(self):
        self.verifier = LocalVerifier()
        self.account = "synthetic-user"

    def test_valid_response_accepted_once(self):
        challenge = self.verifier.issue(self.account)
        response = self.verifier.expected_response(challenge)
        self.assertTrue(self.verifier.verify(challenge, response))
        self.assertFalse(self.verifier.verify(challenge, response))

    def test_response_cannot_be_replayed_on_fresh_challenge(self):
        old = self.verifier.issue(self.account)
        response = self.verifier.expected_response(old)
        fresh = self.verifier.issue(self.account)
        self.assertFalse(self.verifier.verify(fresh, response))

    def test_account_field_is_authenticated(self):
        challenge = self.verifier.issue(self.account)
        response = self.verifier.expected_response(challenge)
        altered = replace(challenge, account="other-user")
        self.assertFalse(self.verifier.verify(altered, response))

    def test_nonce_field_is_authenticated(self):
        challenge = self.verifier.issue(self.account)
        response = self.verifier.expected_response(challenge)
        altered = replace(challenge, nonce=secrets.token_hex(32))
        self.assertFalse(self.verifier.verify(altered, response))

    def test_version_field_is_authenticated_and_version_checked(self):
        challenge = self.verifier.issue(self.account)
        response = self.verifier.expected_response(challenge)
        altered = replace(challenge, version=2)
        self.assertFalse(self.verifier.verify(altered, response))

    def test_empty_account_rejected(self):
        with self.assertRaises(ValueError):
            self.verifier.issue("")


if __name__ == "__main__":
    unittest.main()
