"""HUMANKEY Experiment 003: do challenge permutations resist observation?

Synthetic-only comparison:
- static: each semantic cue always has the same private response;
- shuffled: display positions change, but semantic cue identity is still visible;
- session-keyed: a secret-keyed PRF-like transform changes the response per session.

The session-keyed arm is a model of standard cryptographic randomization, not a
new cipher and not a deployable HUMANKEY protocol. The key is assumed secret.
"""
from __future__ import annotations

import hashlib
import hmac
import random

CUES = 8
CHOICES = 4
TRAIN_SESSIONS = 40
TEST_SESSIONS = 20
TRIALS_PER_SESSION = 160
SEED = 20261224
SYNTHETIC_KEY = b"experiment-003-only-not-a-real-secret"


def _base_mapping() -> list[int]:
    rng = random.Random(SEED)
    return [rng.randrange(CHOICES) for _ in range(CUES)]


def _prf_response(cue: int, session: int) -> int:
    message = f"HUMANKEY-EXP003|{session}|{cue}".encode()
    digest = hmac.new(SYNTHETIC_KEY, message, hashlib.sha256).digest()
    return int.from_bytes(digest[:4], "big") % CHOICES


def _trials(session: int, *, shuffled: bool) -> list[tuple[int, int]]:
    rng = random.Random(SEED + session)
    mapping = _base_mapping()
    order = list(range(CUES))
    if shuffled:
        rng.shuffle(order)
    # Each trial exposes a semantic cue label and the selected response.
    return [(cue, mapping[cue]) for cue in order for _ in range(TRIALS_PER_SESSION // CUES)]


def _majority_predictor(training: list[tuple[int, int]]) -> dict[int, int]:
    counts: dict[int, dict[int, int]] = {}
    for cue, response in training:
        counts.setdefault(cue, {})
        counts[cue][response] = counts[cue].get(response, 0) + 1
    return {cue: max(options, key=options.get) for cue, options in counts.items()}


def _accuracy_static(*, shuffled: bool) -> float:
    train = [pair for session in range(TRAIN_SESSIONS)
             for pair in _trials(session, shuffled=shuffled)]
    predictor = _majority_predictor(train)
    test = [pair for session in range(TRAIN_SESSIONS, TRAIN_SESSIONS + TEST_SESSIONS)
            for pair in _trials(session, shuffled=shuffled)]
    return sum(predictor[cue] == response for cue, response in test) / len(test)


def _accuracy_session_keyed() -> float:
    # Attacker learns every response in training sessions. Test sessions have
    # fresh contexts; the attacker has no secret key to derive their outputs.
    learned = {
        (session, cue): _prf_response(cue, session)
        for session in range(TRAIN_SESSIONS)
        for cue in range(CUES)
    }
    rng = random.Random(SEED + 999)
    correct = 0
    total = 0
    for session in range(TRAIN_SESSIONS, TRAIN_SESSIONS + TEST_SESSIONS):
        for _ in range(TRIALS_PER_SESSION):
            cue = rng.randrange(CUES)
            # Best simple strategy without the key: random choice.
            guess = rng.randrange(CHOICES)
            actual = _prf_response(cue, session)
            correct += guess == actual
            total += 1
    return correct / total


def run() -> int:
    static = _accuracy_static(shuffled=False)
    shuffled = _accuracy_static(shuffled=True)
    keyed = _accuracy_session_keyed()
    print("HUMANKEY Experiment 003: observation resistance")
    print("Attacker: observes 40 synthetic sessions, predicts 20 fresh sessions.")
    print("Strategy                         | Fresh-session accuracy")
    print(f"Static relationship              | {static:.1%}")
    print(f"Shuffled display, visible labels  | {shuffled:.1%}")
    print(f"Secret-keyed session transform   | {keyed:.1%}")
    print("\nExpected interpretation:")
    print("- Shuffling positions alone does not hide a stable semantic mapping.")
    print("- A secret-keyed fresh-session transform blocks this simple cross-session")
    print("  learner, but moves security into key protection and protocol design.")
    print("- This is a toy PRF demonstration, not proof against AI or a full attack.")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
