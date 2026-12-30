---
tags:
  - riemann-hypothesis
  - rsa
  - cryptography
  - number-theory
---

The implications of the **Riemann Hypothesis (RH) for RSA are interesting, but perhaps not what you would expect: it could improve our ability to identify prime numbers, but it does not directly make RSA easier to crack.**

There are two fundamentally different mathematical problems involved.

## 1. RSA relies on two large prime numbers

When generating an RSA-2048 key, the system:

1. Generates a large random number.
2. Checks whether it is prime.
3. Repeats until it finds two suitable primes, \(p\) and \(q\).
4. Multiplies them to produce the public modulus:

\[
N = p \times q
\]

The public key contains \(N\), but the private key depends on knowing \(p\) and \(q\).

The security assumption is that finding those two factors from their product is computationally difficult.

## 2. Prime detection versus prime factorisation

This distinction is crucial.

| Problem | What are we trying to do? | Difficulty |
|---|---|---|
| Prime detection | Determine whether a number is prime | Relatively easy |
| Prime generation | Find two sufficiently large primes | Relatively easy |
| Prime factorisation | Recover p and q from N | Extremely difficult for sufficiently large RSA keys |

For example:

- Given 97, determining that it is prime is easy.
- Given 97 × 101 = 9797, finding its factors is also easy.
- Given a 2048-bit RSA modulus, recovering its two prime factors is a completely different challenge.

## 3. Where does Riemann come into this?

There is an important connection between the **Generalized Riemann Hypothesis (GRH)** and certain primality-testing algorithms.

One example is the Miller primality test.

Under GRH, mathematicians can establish bounds on how many test values need to be examined to conclusively establish whether a number is prime.

This means that proving the primality of a candidate can become theoretically more straightforward.

The important distinction is that the original Riemann Hypothesis alone is not sufficient for this result; it is the generalized version that matters. [National Academies](https://www.nationalacademies.org/read/2026/chapter/5?utm_source=chatgpt.com)

## 4. What changes if the Riemann Hypothesis is proven?

Assuming the recently announced proof is correct and establishes the required generalized results:

| Area | Potential implication |
|---|---|
| Prime number distribution | Stronger mathematical guarantees |
| RSA key generation | More theoretical certainty for certain primality tests |
| Prime detection | Improved mathematical guarantees for particular algorithms |
| RSA factorisation | No known direct improvement |
| RSA encryption security | No immediate weakening |

There is an interesting nuance: modern RSA implementations already use highly reliable probabilistic primality tests, particularly Miller–Rabin. They do not need to rely on the Generalized Riemann Hypothesis. [KDDI Tech note](https://tech-note.kddi.com/n/ne7756eb4c9be?hl=en\&utm_source=chatgpt.com)

## 5. The really important distinction

Think of it this way:

Imagine a warehouse containing billions of boxes, each labelled with a number.

- Riemann helps us understand the mathematical distribution of boxes containing prime numbers.
- RSA security depends on finding which two particular prime-numbered boxes were multiplied together to produce a specific number.

Knowing exactly how primes are distributed does not automatically tell you which two primes produced a particular product.

**My conclusion:** The Riemann Hypothesis is a major breakthrough for number theory, but it is not an RSA-breaking discovery.

The genuinely existential threat to traditional RSA is quantum computing and Shor's algorithm, which can theoretically factor large integers efficiently on a sufficiently powerful fault-tolerant quantum computer.

That is a much more direct threat to RSA than the Riemann Hypothesis. [MIT OpenCourseWare](https://ocw.mit.edu/courses/6-1200j-mathematics-for-computer-science-spring-2024/mit6_1200j_s24_lec10.pdf?utm_source=chatgpt.com#page=5)