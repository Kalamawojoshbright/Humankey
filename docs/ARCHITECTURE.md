# HUMANKEY architecture proposal

## Design concept

The user's idea is a private state made from multiple modalities and relationships: images, numbers, ordering, rotation, object positions, sounds and physical interaction. An attacker may recognize each visible item yet lack the private rule connecting them.

The research question is whether this can add useful security without turning the challenge into a predictable, observable or frustrating puzzle.

## Layers

### A. Enrollment
- Let the user define a small set of challenge elements and private relationships.
- Measure the actual response space and reject weak/common choices.
- Explain what is stored locally and remotely.
- Never assume that a personal photo or fact is secret.

### B. Challenge generation
- Generate unpredictable, one-time challenges.
- Bind every response to a unique nonce, account identifier and protocol version.
- Prevent challenge reuse and downgrade to weaker modes.
- Avoid revealing a stable response that can be replayed.

### C. Human response
- Present the challenge in a clear, accessible interface.
- Accept the user's chosen multimodal interaction.
- Normalize input carefully; overly tolerant matching can enlarge the attack surface.
- Do not rely on timing or motor behaviour as a secret unless separately evaluated.

### D. Cryptographic boundary
- Use established cryptographic libraries and protocols.
- Do not design a custom cipher or custom hash.
- Use a vetted password KDF for low-entropy passwords; a KDF does not create entropy.
- Prefer passkeys/WebAuthn for production authentication.
- Investigate post-quantum standards only where public-key cryptography is actually needed.

### E. Verification and recovery
- Apply rate limits, monitoring and safe session handling.
- Keep recovery at least as strong as the primary method.
- Avoid storing raw challenge answers or unnecessary media.
- Provide a secure revocation and re-enrollment path.

### F. Independent red team
- Attack the design with scripts, statistical analysis and multimodal models.
- Test observation, replay, phishing, brute force, database theft and recovery.
- Publish reproducible results and redesign failed components.

## Trust boundaries

- User device: may be lost, rooted, infected or observed.
- Network: assume hostile; use authenticated encrypted transport in any future service.
- Server: may be compromised; minimize verifier value.
- Recovery channel: treat as a separate high-risk authentication system.

## Baseline comparison

HUMANKEY must be compared with a correctly implemented passkey, not only with weak passwords. A new design is useful only if it demonstrates a measurable benefit without introducing a worse phishing, recovery or usability weakness.
