# Experiment 001 — Black-box observation and replay

## Question

Can an observer reuse a captured HUMANKEY demonstration response, or alter the
challenge fields, to authenticate a different session?

## Hypothesis

If the response is cryptographically bound to the account, protocol version
and fresh nonce, a captured response should not authenticate a changed or new
challenge. A previously accepted challenge must not be accepted twice.

## Setup

- Use only the local synthetic account `synthetic-user`.
- Run `python -m prototype.attacker_lab` from the repository root.
- The simulated observer sees one challenge/response pair.
- The observer does not receive the verifier's HMAC secret.

## Attack cases

1. Confirm a valid response is accepted once.
2. Replay the same challenge and response.
3. Submit the captured response against a fresh challenge.
4. Change the account field.
5. Change the nonce.
6. Downgrade the protocol version.

## Pass criteria

All six checks must pass. Any failed check blocks the next experiment until
the protocol sketch is corrected and the cause is documented.

## What this experiment does NOT prove

- It does not prove the human-created puzzle is hard to guess.
- It does not measure resistance to AI inference or repeated observation of
  human responses.
- It does not prove the system is tamper-proof, uncloneable or production-ready.
- It tests a local HMAC protocol sketch, not a new cryptographic construction.

The next experiment should evaluate whether an observer can learn a synthetic
human-defined relationship from repeated challenge/response examples, and
compare it with a randomized challenge design. Keep the puzzle and data
synthetic.
