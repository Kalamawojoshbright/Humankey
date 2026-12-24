import unittest

from prototype.adaptive_lab import (
    _accuracy_session_keyed,
    _accuracy_static,
)


class AdaptiveChallengeTests(unittest.TestCase):
    def test_visual_shuffle_does_not_hide_semantic_mapping(self):
        static = _accuracy_static(shuffled=False)
        shuffled = _accuracy_static(shuffled=True)
        self.assertGreater(static, 0.95)
        self.assertGreater(shuffled, 0.95)

    def test_fresh_secret_keyed_context_blocks_simple_cross_session_learning(self):
        accuracy = _accuracy_session_keyed()
        self.assertGreater(accuracy, 0.20)
        self.assertLess(accuracy, 0.30)


if __name__ == "__main__":
    unittest.main()
