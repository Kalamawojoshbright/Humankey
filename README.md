# HUMANKEY

**Human-centred, multimodal authentication — adversarial security research**

HUMANKEY explores whether a user-defined combination of visual, spatial, numeric, audio and interaction-based cues can make authentication more usable without weakening cryptographic security.

> **Research status:** early prototype. HUMANKEY is not a production authenticator and must not protect real accounts, funds, devices or sensitive data.

## The central question

Can a person create a private set of relationships between ordinary-looking inputs—rather than memorizing one static password—and reliably reproduce the intended response when challenged, while an observer or automated attacker cannot predict it?

The project treats this as a testable hypothesis, not a claim that AI/AGI can never solve it.

## Security principle

Human-created puzzles are not cryptography. A hidden image, obscure sequence, personal fact or clever interaction may be guessed, observed, phished, recorded or learned.

HUMANKEY therefore separates:
1. **Human interaction:** user-defined multimodal challenge and response.
2. **Cryptographic protection:** standard, reviewed cryptographic primitives and high-entropy keys.
3. **Protocol protection:** fresh challenges, replay resistance, rate limits and safe recovery.
4. **Adversarial evaluation:** automated attacks, usability tests and documented failures.

The prototype will never invent a new cipher. Production designs should prefer established passkeys/WebAuthn and vetted cryptographic libraries.

## Repository map

- `docs/THREAT_MODEL.md` — assets, attackers, assumptions and out-of-scope claims.
- `docs/ARCHITECTURE.md` — proposed system layers and trust boundaries.
- `docs/RESEARCH_PLAN.md` — experiments, metrics and milestones.
- `prototype/` — deliberately limited local research demonstrator.
- `tests/` — tests for protocol properties and failure cases.

## Quick start

Requires Python 3.10+.

```bash
python -m unittest discover -s tests -v
python -m prototype.demo
```

No third-party packages are required for the initial demo.

## Non-goals

- No promise of being unbreakable or AGI-proof.
- No collection of real passwords, biometric data or personal secrets.
- No testing against systems or accounts without explicit authorization.
- No replacement for passkeys or established authentication in this research stage.

## Research standard

Every security claim must be tied to a stated threat model and reproducible test. Report weaknesses openly. Compare against a passkey baseline for phishing resistance, recovery, usability and attack cost.

## Project status

Milestone 0: repository and research foundation.  
Milestone 1: local challenge-response demonstrator and automated tests.  
Milestone 2: adversarial evaluation and design revisions.
