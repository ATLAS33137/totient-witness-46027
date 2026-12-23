# An exact least totient witness of 46,027

For every natural parameter t, the explicit integer N(t) admits a representation x² + y² + φ(z²) with x ≤ y and z = 46,027 prime. Every representation with z positive has z ≥ 46,027. The bound t < N(t) gives an unbounded family. This is a partial result related to [OEIS A262311](https://oeis.org/A262311) and [MathOverflow 316298](https://mathoverflow.net/q/316298).

The generator selected modular conditions and a compatible sum of two squares via the Chinese remainder theorem. Lean verifies every exclusion in finite batches. A proved recurrence computes Euler's totient using the least prime factor. For each smaller z, the certificate forces the difference N(t) − φ(z²) to be 3 modulo 4 or to have an odd valuation at a prime congruent to 3 modulo 4. The latter certificate checks valuation exactly one. The concrete witness congruence is also checked by kernel reduction.

Challenge.lean states the exact declarations listed in comparator.json. Solution.lean supplies their proofs. Build with the pinned Lean toolchain and Mathlib dependency using lake build. Only the statement module uses the intentional challenge placeholders.

This is AI-assisted work. The formalization metadata records its scope and provenance. The proof development is Apache-2.0.
