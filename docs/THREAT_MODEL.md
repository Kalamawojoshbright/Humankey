# HUMANKEY threat model

## 1. Assets to protect

- A user's ability to authenticate to a relying service.
- The cryptographic authentication key or verifier material.
- Challenge freshness and session integrity.
- Enrollment and recovery processes.
- User privacy: challenge choices, media and interaction traces.

## 2. Attacker capabilities

The research must assume an attacker may:

- Observe one or more authentication sessions.
- Record screenshots, screen video, audio or interaction timing.
- Know the public algorithm and application source code.
- Enumerate likely images, numbers, layouts and common human choices.
- Use scripts, machine learning and multimodal AI to classify or predict responses.
- Replay previously captured requests.
- Attempt online guessing and denial of service.
- Steal or modify local application data.
- Phish a user into revealing a response.
- Exploit weak enrollment, backup or account recovery.
- Obtain a verifier database, depending on the deployment model.

## 3. Security goals

A future design should aim for:

- **Authentication:** only an enrolled user with the required secret/key can authenticate.
- **Freshness:** captured responses cannot be replayed as valid new sessions.
- **Integrity:** challenges and responses cannot be silently altered.
- **Rate limiting:** online guessing is bounded.
- **Privacy:** avoid storing unnecessary personal images, audio or behavioural traces.
- **Recoverability:** account recovery does not become the easiest attack path.
- **Usability:** legitimate users can complete authentication reliably.

## 4. Important limitations

A visual or cognitive puzzle does not automatically provide entropy. User choices are often predictable, and a repeated response can be observed. A secret transformation can leak through repeated challenges.

A server-side verifier can be attacked offline if it enables cheap guesses. A compromised device may expose user input. A malicious site can imitate the challenge. Human unpredictability is not a substitute for a cryptographic key.

No claim of resistance to all AI, AGI, hacking or quantum attacks is accepted without a precise model and evidence.

## 5. Quantum threat model

A sufficiently capable cryptographically relevant quantum computer would affect some widely used public-key algorithms. It does not make every authentication scheme instantly breakable. The project should evaluate standards-based post-quantum options when the protocol design reaches that stage. Do not invent a post-quantum algorithm.

## 6. Out of scope for the prototype

- Real-world account protection.
- Malware detection or endpoint security.
- Testing third-party services.
- Biometrics or sensitive personal data.
- Claims of formal cryptographic security.

## 7. Required adversarial tests

1. Replay a captured response against a fresh challenge.
2. Guess common and low-entropy user choices.
3. Infer responses from repeated observations.
4. Test challenge enumeration and predictable random values.
5. Tamper with challenge and response fields.
6. Test rate-limit and lockout behaviour in a future service.
7. Test reset, backup and recovery abuse.
8. Compare success rates for legitimate users and simulated attackers.

Record setup, attacker knowledge, sample size, success rate, false rejects, time and limitations for every experiment.
