import unittest

from prototype.demo import LocalVerifier


class LocalVerifierTests(unittest.TestCase):
    def setUp(self):
        self.verifier = LocalVerifier(key=b"test-key-for-unit-tests-only")
        self.challenge = self.verifier.issue("synthetic-user")
        self.response = self.verifier.expected_response(self.challenge)

    def test_valid_response_is_accepted_once(self):
        self.assertTrue(self.verifier.verify(self.challenge, self.response))

    def test_replay_is_rejected(self):
        self.assertTrue(self.verifier.verify(self.challenge, self.response))
        self.assertFalse(self.verifier.verify(self.challenge, self.response))

    def test_wrong_response_is_rejected(self):
        self.assertFalse(self.verifier.verify(self.challenge, "00" * 32))

    def test_challenge_is_bound_to_account(self):
        altered = type(self.challenge)(
            nonce=self.challenge.nonce,
            account="another-user",
            version=self.challenge.version,
        )
        self.assertFalse(self.verifier.verify(altered, self.response))

    def test_challenges_are_fresh(self):
        first = self.verifier.issue("synthetic-user")
        second = self.verifier.issue("synthetic-user")
        self.assertNotEqual(first.nonce, second.nonce)


if __name__ == "__main__":
    unittest.main()
