# HUMANKEY research plan

## Research hypothesis

A user-defined multimodal relationship challenge may provide a memorable interaction layer. It is not yet known whether it can provide security beyond established authentication methods once observation, guessing, AI inference, phishing and recovery attacks are considered.

## Milestones

### M0 — Foundation
- [x] Define scope and safety boundary.
- [x] Document threat model and architecture.
- [ ] Review prior work: graphical passwords, recognition-based authentication, cognitive authentication, passkeys and challenge-response protocols.

### M1 — Local demonstrator
- [ ] Implement a local-only nonce/HMAC demonstration using standard-library cryptography.
- [ ] Demonstrate that a fresh challenge changes the response.
- [ ] Demonstrate replay rejection.
- [ ] Add tests and clear warnings that this is not production authentication.

### M2 — Human-factor prototype
- [ ] Prototype a user-defined multi-image relationship interface.
- [ ] Keep enrollment data synthetic.
- [ ] Measure completion time, legitimate-user error rate and memorability.
- [ ] Do not collect sensitive personal media.

### M3 — Adversarial evaluation
- [ ] Build a guessing baseline using common choices.
- [ ] Simulate an observer with recorded sessions.
- [x] Test response prediction from repeated observations (Experiment 002).
- [ ] Test replay, tampering, challenge collisions and rate-limit bypass.
- [x] Compare static, shuffled-display and secret-keyed session transforms in a synthetic observer model (Experiment 003).\n- [ ] Evaluate multimodal AI inference only on synthetic or consented test data.

### M3.5 — Adaptive challenge research\n- [x] Test whether visual shuffling alone reduces leakage.\n- [x] Compare fresh-session secret-keyed transforms against stable mappings.\n- [ ] Test online guessing, replay, key compromise and usability costs of adaptive challenges.\n\n### M4 — Comparative evaluation
- [ ] Compare with passwords and passkeys under the same threat model.
- [ ] Measure phishing resistance, recovery risk, accessibility and user friction.
- [ ] Publish negative results as well as improvements.

## Metrics

- Attacker success rate at fixed query budgets.
- Effective response entropy, not merely number of UI choices.
- False acceptance and false rejection rates.
- Median and 95th-percentile completion time.
- Replay acceptance rate (target: zero in protocol tests).
- Challenge collision rate.
- Recovery compromise rate.
- User abandonment and accessibility issues.

## Research rules

- Use synthetic accounts and data.
- Test only systems owned by the project or explicitly authorized.
- Do not store real credentials or private photos in the repository.
- Keep reproducible scripts, fixed random seeds where appropriate, and clear experiment limitations.
- Never describe a prototype as unhackable, AGI-proof or quantum-proof.
