---
tags:
  - post-quantum-cryptography
  - cryptography
  - cybersecurity
  - artificial-intelligence
---

# Post-quantum cryptography: state of the art and the impact of AI

**Status reviewed:** 29 December 2026
**Scope:** Public-key cryptography, standardisation, implementation security, and recent AI-assisted cryptanalysis.

## Executive summary

Post-quantum cryptography (PQC) consists of cryptographic algorithms designed to
run on ordinary computers while resisting attacks from both classical and
future cryptographically relevant quantum computers. It is not quantum
cryptography and does not require quantum hardware.

The practical baseline is now established: NIST has published three principal
standards—ML-KEM for establishing shared secrets, ML-DSA for digital
signatures, and SLH-DSA as a hash-based signature alternative. HQC is being
standardised as a second, mathematically different key-encapsulation option,
while FN-DSA (Falcon) is progressing through the FIPS 206 standardisation
process. Migration is no longer a purely theoretical planning exercise.

AI changes the threat picture in two ways. First, advanced models can help
researchers find mathematical weaknesses and implementation bugs much faster
than before. Second, machine learning can improve practical side-channel
attacks that recover secrets from power consumption, timing, electromagnetic
emissions, or other physical leakage. These are different attack classes and
must not be conflated with a quantum computer breaking the underlying
mathematical problem.

The most important qualification is that **the public AI cryptanalysis results
reported by the end of 2026 do not demonstrate a practical break of the three
final NIST PQC standards**. They do, however, show why standards, parameters,
implementations, and migration plans must remain subject to continuous review.

## 1. Why post-quantum cryptography is needed

Today's widely deployed public-key systems rely heavily on mathematical
problems that are believed to be hard for conventional computers:

- RSA relies on the difficulty of factoring large integers.
- Diffie–Hellman and elliptic-curve cryptography rely on discrete-logarithm
  problems.

A sufficiently capable, fault-tolerant quantum computer running Shor's
algorithm could solve the relevant factoring and discrete-logarithm problems
far more efficiently. That would undermine RSA, finite-field Diffie–Hellman,
ECDH, ECDSA, and similar systems.

This creates a **harvest now, decrypt later** risk. An attacker can record
sensitive encrypted traffic today and retain it until a future quantum
computer can decrypt it. Data that must remain confidential for many years
therefore deserves early attention, even though no publicly known quantum
computer can currently break production RSA or elliptic-curve deployments at
scale.

Grover's algorithm has a more limited effect on symmetric cryptography and
hash search. It does not create the same catastrophic break as Shor's
algorithm against RSA and ECC. Using appropriately sized symmetric keys and
hash outputs remains an important part of a quantum-readiness strategy.

## 2. The standardised algorithms

NIST published its first three PQC Federal Information Processing Standards
in August 2024. They are the primary starting point for new deployments.

| Standard | Algorithm | Purpose | Mathematical basis | Practical role |
| --- | --- | --- | --- | --- |
| [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) | **ML-KEM** (derived from CRYSTALS-Kyber) | Key-encapsulation mechanism (KEM) | Module learning with errors (module lattices) | Establishes a shared secret for protocols such as TLS. It replaces the public-key key-establishment role commonly served by RSA or Diffie–Hellman. |
| [FIPS 204](https://csrc.nist.gov/pubs/fips/204/final) | **ML-DSA** (derived from CRYSTALS-Dilithium) | Digital signature | Module lattices; Module-LWE and related lattice problems | General-purpose post-quantum signatures for certificates, software updates, and authentication. |
| [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final) | **SLH-DSA** (derived from SPHINCS+) | Digital signature | Hash functions | A conservative, hash-based signature alternative with different assumptions, generally larger signatures and different performance trade-offs. |

A KEM is not simply another name for public-key encryption. The sender
encapsulates a shared secret to the recipient's public key; the recipient uses
the private key to decapsulate the ciphertext and obtain the same secret. The
shared secret is then used with symmetric cryptography to protect data.

### Algorithms being added to the portfolio

- **HQC:** NIST selected the code-based Hamming Quasi-Cyclic (HQC) KEM in
  March 2025 for standardisation. It is intended to complement ML-KEM using a
  different mathematical foundation. As of this review date, it is in the
  standardisation process rather than a replacement for FIPS 203.
- **FN-DSA (Falcon):** NIST selected Falcon for standardisation and is
  developing FIPS 206. It is a lattice-based signature scheme with attractive
  signature and performance characteristics, but its implementation and
  specification are more complex. Treat it as an emerging standard until the
  final FIPS publication is available.
- **Additional signature candidates:** NIST continues to evaluate further
  signature schemes to diversify the portfolio and address use cases not
  optimally served by ML-DSA or SLH-DSA.

The distinction between *standardised*, *selected for standardisation*, and
*under evaluation* matters. A selected candidate is not automatically a
published standard or an approved drop-in replacement.

## 3. What is state of the art in deployment?

### Key establishment

ML-KEM is the principal standardised choice for new post-quantum key
establishment. In real protocols, deployments may combine it with a classical
key exchange during the transition. A hybrid exchange such as X25519 plus
ML-KEM is designed so that the session remains protected if at least one of
the component exchanges remains secure, assuming the hybrid construction and
protocol are correctly designed.

Hybridisation is a migration technique, not a permanent substitute for
cryptographic agility. It increases message sizes and implementation
complexity, and the exact protocol construction must follow current standards
and implementation guidance. It also does not protect against a flaw in the
shared protocol, endpoint, random-number generator, or implementation.

### Digital signatures

ML-DSA is the general-purpose standardised post-quantum signature choice.
SLH-DSA provides a useful alternative based on hash-function security rather
than lattice assumptions. The trade-off is typically larger signatures and
slower operations. Stateful hash-based signatures such as LMS and XMSS are
also standardised for specialised environments, but their state must be
managed correctly; accidental state reuse can be catastrophic.

### Algorithm diversity

The first PQC portfolio is not perfectly diverse. ML-KEM and ML-DSA both rely
on structured-lattice assumptions, while FN-DSA is also lattice-based but
uses a distinct NTRU construction. SLH-DSA uses hash-function assumptions,
and HQC is code-based. This diversity matters because a breakthrough against
one mathematical family could affect several algorithms at once.

A hybrid classical-plus-PQC exchange helps manage transition risk, but it does
not eliminate the risk of relying on a narrow set of post-quantum mathematical
assumptions. Algorithm diversity and implementation robustness are separate
security dimensions.

## 4. What AI changes: three distinct attack surfaces

It is useful to distinguish three categories. They have different
preconditions and implications.

### 4.1 AI-assisted mathematical cryptanalysis

Frontier AI systems can search literature, develop conjectures, write code,
run experiments, and combine mathematical techniques. This can shorten the
research cycle for finding weaknesses in the mathematical assumptions or
constructions of cryptographic schemes.

A prominent public example appeared in July 2026. Anthropic reported that
Claude Mythos Preview helped develop an improved key-recovery attack against
**HAWK**, a post-quantum signature candidate that was still under evaluation
and was not one of the final NIST standards. The model identified a useful
symmetry in HAWK's lattice structure. Anthropic reported that the attack
reduced the estimated work factor for HAWK-256 from approximately 2^64 to
2^38, while attacks on larger parameter sets remained exponential and
impractical. The result weakened the candidate's security estimates; it did
not break ML-DSA, ML-KEM, or SLH-DSA, and it did not demonstrate a practical
break of deployed systems.

The significance is methodological: an AI-assisted research team found a
non-obvious mathematical weakness after substantial human review, in roughly
60 hours of work. AI does not make every hard mathematical problem easy, but
it can materially increase the speed and breadth of cryptanalytic exploration.

### 4.2 AI-assisted side-channel attacks on implementations

A mathematically sound algorithm can still leak its secret key through the
way it is implemented. Examples include:

- power consumption during polynomial arithmetic;
- execution-time differences and cache behaviour;
- electromagnetic emissions;
- memory access patterns or fault behaviour.

Machine-learning models can classify subtle patterns in these measurements.
They may be trained on a device with known keys and then used to infer secret
intermediate values from a target device. This is especially relevant to
embedded devices, smart cards, hardware security modules, and other systems
where an attacker can observe or physically access the device.

Published research illustrates the risk:

- A 2025 study of ML-KEM on an STM32F415 microcontroller reported a deep
  learning power-analysis experiment with a 99.98% attack success rate and
  recovery of a 32-byte key from a single trace in its specific experimental
  setup. This is evidence of a vulnerable implementation and attack setup,
  not evidence that the abstract ML-KEM standard is mathematically broken or
  that every ML-KEM implementation is vulnerable in the same way.
- Research presented at ACM CCS 2026 reported key recovery against an
  ML-DSA-87 implementation using a small number of power traces, including
  results against a first-order masked implementation. This reinforces that
  masking must be evaluated against realistic attacks and that implementation
  countermeasures are not automatically sufficient.

These attacks are not necessarily enabled by generative AI. Some use
conventional machine-learning techniques. The important point is that AI and
ML can improve profiling, signal extraction, and classification, making
physical leakage more exploitable.

### 4.3 AI-assisted software vulnerability discovery

AI coding and reasoning agents can also find mistakes in cryptographic
libraries and applications: incorrect parameter validation, unsafe memory
handling, nonce or randomness misuse, timing leaks, faulty protocol state
machines, and errors in the use of cryptographic APIs.

These are implementation or integration failures, not attacks on the
mathematical problem underlying the algorithm. They can nevertheless expose
real secrets and can affect both classical and post-quantum systems. A
migration to PQC that introduces immature or poorly reviewed code can
therefore create new vulnerabilities even while removing the quantum risk.

## 5. The late-2026 AI cryptography announcements

In December 2026, Anthropic and OpenAI jointly stated that researchers using
unreleased models had independently found mathematical weaknesses in some
cryptography protecting the internet. The companies said that the findings
did **not** affect NIST's post-quantum standards and were not an immediate
threat to the public. They did not publish the technical details, and the
public statement explicitly distinguished these findings from Anthropic's
earlier lattice-cryptography research.

The companies said they were accelerating migration of their own systems to
post-quantum cryptography, targeting the first half of 2027, with critical
systems earlier. The public information available on 29 December 2026 is not
sufficient to independently assess the undisclosed weaknesses or identify
the affected classical algorithms. It would be inaccurate to infer that
ML-KEM, ML-DSA, or SLH-DSA has been broken by these announcements.

The broader lesson is that frontier AI may lower the cost and time required
to discover mathematical weaknesses in cryptography. Responsible disclosure,
independent review, and careful communication are essential: premature
speculation can cause unnecessary alarm, while suppressing legitimate
cryptographic research would deprive defenders of the opportunity to fix
weaknesses before attackers exploit them.

## 6. What organisations should do now

1. **Build a cryptographic inventory.** Find where RSA, finite-field DH,
   ECDH, ECDSA, certificates, key exchange, signatures, and cryptographic
   libraries are used. Include devices, embedded systems, backups, VPNs,
   identity systems, code signing, and third-party services.
2. **Prioritise data by confidentiality lifetime.** Information that must
   remain secret for years is exposed to harvest-now-decrypt-later risk.
   Prioritise long-lived sensitive data and systems with long replacement
   cycles.
3. **Adopt published standards.** Use ML-KEM, ML-DSA, and SLH-DSA through
   maintained, reviewed cryptographic libraries and protocol implementations.
   Do not invent a proprietary algorithm or protocol.
4. **Use hybrid key establishment where appropriate.** Follow current
   protocol standards and national guidance. Treat hybrid modes as a
   transition strategy and plan for a maintainable end state.
5. **Design for cryptographic agility.** Avoid hard-coding one algorithm or
   parameter set throughout an application. Make algorithms, keys,
   certificates, and protocol versions replaceable through controlled
   configuration and lifecycle processes.
6. **Harden implementations.** Use constant-time code where applicable,
   secure randomness, side-channel countermeasures, memory-safe engineering,
   fault protections, and independent testing. For devices exposed to physical
   attackers, assess power, timing, and electromagnetic leakage.
7. **Test interoperability and performance.** PQC keys, ciphertexts, and
   signatures can be larger than their classical counterparts. Test network
   MTUs, certificate chains, handshake fragmentation, storage, constrained
   devices, latency, and denial-of-service exposure.
8. **Track standards and cryptanalysis.** Monitor NIST, IETF, national
   cybersecurity agencies, and peer-reviewed cryptographic research. Keep a
   plan for changing parameters or algorithms if new evidence changes the
   security assessment.

NIST's transition plan calls for moving away from quantum-vulnerable
algorithms over the coming years, with the goal of removing them from its
standards by 2035 and earlier action for higher-risk uses. Organisations
should use the current national and sector-specific timelines applicable to
their systems rather than treating 2035 as a reason to wait.

## 7. Bottom line

PQC has moved from competition to deployment. ML-KEM, ML-DSA, and SLH-DSA
form the current standardised foundation; HQC and FN-DSA are important parts
of the evolving portfolio. The largest near-term challenge is not waiting for
a quantum computer: it is finding, prioritising, and migrating the many
systems that still depend on vulnerable public-key cryptography.

AI raises the stakes by accelerating both cryptanalytic research and attacks
against real implementations. The evidence available at the end of 2026
supports vigilance, faster migration, better implementation testing, and
algorithm diversity—not the claim that the current NIST PQC standards have
been broken.

## Further reading and primary sources

- [NIST Post-Quantum Cryptography project](https://csrc.nist.gov/projects/post-quantum-cryptography) — standards, migration, and ongoing standardisation.
- [FIPS 203: ML-KEM](https://csrc.nist.gov/pubs/fips/203/final).
- [FIPS 204: ML-DSA](https://csrc.nist.gov/pubs/fips/204/final).
- [FIPS 205: SLH-DSA](https://csrc.nist.gov/pubs/fips/205/final).
- [NIST IR 8547: Transition to Post-Quantum Cryptography Standards](https://nvlpubs.nist.gov/nistpubs/ir/2026/nist.ir.8547.pdf) — transition guidance and timelines.
- [RFC 9958: Post-Quantum Cryptography for Engineers](https://www.rfc-editor.org/rfc/rfc9958.html) — protocol and engineering considerations.
- [Anthropic: Discovering cryptographic weaknesses with Claude](https://www.anthropic.com/research/discovering-cryptographic-weaknesses) — public HAWK and reduced-round AES research, July 2026.
- [HAWK-n key recovery reduces to SVP in dimension n/2+1](https://assets.claude.com/e8d50c167ad47beeb03d6109a4a484be95cb38ea.pdf) — technical paper on the HAWK result.
- [Joint statement from Anthropic and OpenAI on recent advances in cryptography](https://www.anthropic.com/news/joint-statement-cryptography) — December 2026 announcement.
- [Deep-learning side-channel analysis of ML-KEM on embedded devices](https://cccisa.ccisa.org.tw/article/view/3211) — 2025 experimental study.
- [When Module Lattice Leaks: Horizontal Fusion Attacks on ML-DSA Implementation](https://eprint.iacr.asia/2026/1904.pdf) — 2026 implementation-attack research.
- [The single-lattice problem: Monoculture risk in standardised post-quantum cryptography](https://doi.org/10.1016/j.array.2026.101226) — discussion of mathematical-assumption diversity.

---

*This document is an engineering-oriented overview, not a cryptographic design
specification or deployment approval. For production decisions, follow the
latest applicable standards and guidance from the relevant national and
sectoral authorities.*
