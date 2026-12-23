# Least totient witnesses in sums of two squares

For a representable positive integer N, let the least witness be the smallest positive z for which N = x² + y² + φ(z²), with x and y natural numbers. The explicit family N(t) in this repository has least witness **46,027** for every natural t. The attaining witness is prime, the two squares can be ordered, and the lower bound holds for all positive z, including composite z.

## Comparison with earlier examples

In [Zhi-Wei Sun's MathOverflow post](https://mathoverflow.net/q/316298), 94,415 has least witness 223 subject to the requirement that the larger square root or z be prime. When that restriction is dropped, the exact minimum is 49, attained by 94² + 289² + φ(49²). Lean checks the attainment and excludes all 48 smaller positive witnesses. [OEIS A262311](https://oeis.org/A262311) uses Sun's prime restriction.

The accompanying exact computation uses the unrestricted definition for every input from 1 through 10,000,000. The running maximum is 139 through 1,000,000 and 347 through 10,000,000. The latter occurs only at 9,588,063. The explicit family therefore has a least witness over 132 times that finite maximum. These two scan results are computational benchmarks and are auditable with `python3 scan.py`. The Lean certificate separately proves the exact 94,415 comparison and the explicit infinite family.

## Which witness values can occur?

For every prime p and every threshold T, there is an input N > T whose least positive witness is exactly p. Thus no uniform bound on the least witness can hold, even among inputs that admit a representation with a prime witness. The proof uses one prime congruent to 3 modulo 4 for each smaller candidate, forces valuation one at that prime for the corresponding difference, and combines the coordinate congruences by the Chinese remainder theorem. The explicit 46,027 certificate supplies concrete numerical data for one instance of this general theorem.

The formal results concern least witnesses for constructed representable inputs. The universal representability question remains open.

## Verification

Challenge.lean declares the statements compared against Solution.lean by Palomar. Use `lake build` with the pinned toolchain and Mathlib dependency. Only the challenge file contains intentional statement placeholders. The source for the finite certificate uses a proved totient recurrence and kernel-checked decision batches. The benchmark script is outside the Lean trust base.

AI-assisted work. Apache-2.0.
