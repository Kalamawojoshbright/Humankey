import unittest

from prototype.adaptive_lab import (
    CUES,
    _accuracy_session_keyed,
    _accuracy_static,
    _accuracy_within_session,
)


class AdaptiveChallengeTests(unittest.TestCase):
    def test_visual_shuffle_does_not_hide_semantic_mapping(self):
        self.assertGreater(_accuracy_static(shuffled=False), 0.95)
        self.assertGreater(_accuracy_static(shuffled=True), 0.95)

    def test_fresh_secret_keyed_context_blocks_simple_cross_session_learning(self):
        accuracy = _accuracy_session_keyed()
        self.assertGreater(accuracy, 0.20)
        self.assertLess(accuracy, 0.30)

    def test_current_session_observations_leak_known_cues(self):
        self.assertLess(_accuracy_within_session(0), 0.50)
        self.assertGreater(_accuracy_within_session(4), _accuracy_within_session(0))
        self.assertEqual(_accuracy_within_session(CUES), 1.0)

    def test_invalid_observation_budget_is_rejected(self):
        with self.assertRaises(ValueError):
            _accuracy_within_session(CUES + 1)


if __name__ == "__main__":
    unittest.main()
