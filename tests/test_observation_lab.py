import unittest

from prototype.observation_lab import simulate


class ObservationInferenceTests(unittest.TestCase):
    def test_no_observations_are_near_random_guessing(self):
        accuracy = simulate(0)
        self.assertGreater(accuracy, 0.18)
        self.assertLess(accuracy, 0.32)

    def test_observing_each_stable_cue_reveals_its_response(self):
        baseline = simulate(0)
        observed = simulate(4)
        self.assertGreater(observed, baseline + 0.45)
        self.assertGreater(observed, 0.90)


if __name__ == "__main__":
    unittest.main()
