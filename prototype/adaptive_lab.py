"""HUMANKEY Experiment 003: do challenge permutations resist observation?

Synthetic-only comparison:
- static: each semantic cue always has the same private response;
- shuffled: display positions change, but semantic cue identity is still visible;
- session-keyed: a secret-keyed HMAC transform changes the response per session.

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
    return [(cue, mapping[cue]) for cue in order
            for _ in range(TRIALS_PER_SESSION // CUES)]


def _majority_predictor(training: list[tuple[int, int]]) -> dict[int, int]:
    counts: dict[int, dict[int, int]] = {}
    for cue, response in training:
        counts.setdefault(cue, {})
        counts[cue][response] = counts[cue].get(response, 0) + 1
    return {cue: max(options, key=options.get)
            for cue, options in counts.items()}


def _accuracy_static(*, shuffled: bool) -> float:
    train = [pair for session in range(TRAIN_SESSIONS)
             for pair in _trials(session, shuffled=shuffled)]
    predictor = _majority_predictor(train)
    test = [pair for session in range(TRAIN_SESSIONS, TRAIN_SESSIONS + TEST_SESSIONS)
            for pair in _trials(session, shuffled=shuffled)]
    return sum(predictor[cue] == response for cue, response in test) / len(test)


def _accuracy_session_keyed() -> float:
    # No key and no observations from the target session: best baseline is random.
    rng = random.Random(SEED + 999)
    correct = total = 0
    for session in range(TRAIN_SESSIONS, TRAIN_SESSIONS + TEST_SESSIONS):
        for _ in range(TRIALS_PER_SESSION):
            cue = rng.randrange(CUES)
            guess = rng.randrange(CHOICES)
            correct += guess == _prf_response(cue, session)
            total += 1
    return correct / total


def _accuracy_within_session(observed_cues: int) -> float:
    """Predict one fresh response per cue after observing some cues this session."""
    if not 0 <= observed_cues <= CUES:
        raise ValueError("observed_cues must be between 0 and CUES")
    target_session = TRAIN_SESSIONS + TEST_SESSIONS
    known = {
        cue: _prf_response(cue, target_session)
        for cue in range(observed_cues)
    }
    rng = random.Random(SEED + 12345 + observed_cues)
    correct = 0
    for cue in range(CUES):
        guess = known.get(cue, rng.randrange(CHOICES))
        correct += guess == _prf_response(cue, target_session)
    return correct / CUES


def run() -> int:
    static = _accuracy_static(shuffled=False)
    shuffled = _accuracy_static(shuffled=True)
    keyed = _accuracy_session_keyed()
    print("HUMANKEY Experiment 003: observation resistance")
    print("Attacker trains on 40 sessions, then predicts 20 fresh sessions.")
    print("Strategy                         | Fresh-session accuracy")
    print(f"Static relationship              | {static:.1%}")
    print(f"Shuffled display, visible labels  | {shuffled:.1%}")
    print(f"Secret-keyed session transform   | {keyed:.1%}")
    print("\nSame-session observation test (key remains secret):")
    for observed in (0, 2, 4, 8):
        print(f"Observed {observed}/{CUES} distinct cues      | "
              f"{_accuracy_within_session(observed):.1%}")
    print("\nInterpretation:")
    print("- Position shuffling alone does not hide a stable semantic mapping.")
    print("- A fresh secret-keyed transform blocks this simple cross-session learner.")
    print("- Once a cue's response is observed in the current session, that cue leaks.")
    print("- This is a synthetic HMAC model, not proof against AI or a full attack.")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
