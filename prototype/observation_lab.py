"""HUMANKEY Experiment 002: inference from repeated observations.

Synthetic-only experiment. A user's private mapping associates each visible cue
with one of four responses. An observer records cue/response pairs and predicts
future responses by majority vote. This intentionally simple baseline measures
how much a stable mapping leaks; it does not model all possible HUMANKEY designs.
"""
from __future__ import annotations

import random
from collections import Counter, defaultdict

CUE_COUNT = 8
CHOICE_COUNT = 4
TEST_TRIALS = 800
SEED = 20261224


def simulate(observations_per_cue: int, *, seed: int = SEED) -> float:
    rng = random.Random(seed + observations_per_cue)
    secret = [rng.randrange(CHOICE_COUNT) for _ in range(CUE_COUNT)]
    learned: dict[int, Counter[int]] = defaultdict(Counter)

    for cue in range(CUE_COUNT):
        for _ in range(observations_per_cue):
            learned[cue][secret[cue]] += 1

    correct = 0
    for _ in range(TEST_TRIALS):
        cue = rng.randrange(CUE_COUNT)
        if learned[cue]:
            # Majority vote; random tie-breaking avoids hidden ordering bias.
            counts = learned[cue]
            highest = max(counts.values())
            candidates = [choice for choice, count in counts.items() if count == highest]
            guess = rng.choice(candidates)
        else:
            guess = rng.randrange(CHOICE_COUNT)
        correct += guess == secret[cue]
    return correct / TEST_TRIALS


def run() -> int:
    print("HUMANKEY Experiment 002: repeated-observation inference")
    print("Synthetic setup: 8 visible cue types, 4 possible responses.")
    print("Attacker: records cue/response pairs, then predicts by majority vote.")
    print("Observations per cue | prediction accuracy")
    for count in (0, 1, 2, 4, 8):
        accuracy = simulate(count)
        print(f"{count:>20} | {accuracy:.1%}")
    print("\nInterpretation: a stable deterministic cue-to-response mapping")
    print("can be learned from observations. This is a leakage demonstration,")
    print("not a measured attack against real users or a complete protocol.")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
