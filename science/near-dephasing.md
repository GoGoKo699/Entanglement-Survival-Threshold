# How many transverse errors can a repetition filter tolerate?

In the [Pauli experiment](extension.md), take identity, Z, X and Y probabilities respectively

```math
1/2+\delta,\quad 1/2-\delta-\epsilon,\quad \epsilon/2,\quad \epsilon/2.
```

Let δ decrease to zero and let positive ε be little-o of δ. When ε/δ² diverges, an explicit filter needs asymptotically ε/(2δ²) qubits per arm to achieve any Bell overlap above one half. This is the threshold of the specified filter. It supplies an upper bound on the optimal arm size, strictly smaller in order than 1/δ. For every fixed block length k, the crossover for that filter occurs at ε/δ² tending to 2k, with the strict sides detailed below.

## A phase-basis repetition code

Encode either half of a Bell pair in the span of the two constant X-basis strings of length k. Locally project back to this space and decode if successful. A block passes exactly when all physical X-basis bits are flipped or none is flipped. Write

```math
a=1/2+\delta+\epsilon/2,\quad b=1-a,\quad
c=a-\epsilon,\quad e=b-\epsilon .
```

The two pass probabilities are a and b raised to power k respectively. Conditional phase parity distinguishes the two logical errors in either group. In each group sum the probabilities with sign given by phase parity. These signed sums are c and e raised to power k, because physical X and Y supply the minus sign in the respective groups. Consequently the four logical probabilities are

```math
\frac{a^k\pm c^k}{2(a^k+b^k)},\qquad
\frac{b^k\pm e^k}{2(a^k+b^k)} .
```

The two arms pass together with probability (aᵏ+bᵏ)². On acceptance the overlap with the original Bell state is the sum of squares of these four probabilities, since identical logical Paulis preserve that Bell state up to phase. It exceeds one half exactly when

```math
c^{2k}+e^{2k}>2(ab)^k .
```

A successful local filter with this property certifies entanglement of the unfiltered output. For k = 1, failure of the strict test rules out survival for *every* two-qubit input. Indeed the Bloch contractions are 1−2ε and twice the repeated value 2δ+ε, meaning three values with the latter occurring twice. Their squared sum is at most one precisely on this side, so [Filippov, Rybár and Ziman, Proposition 2](https://arxiv.org/pdf/1110.3757#page=4) applies.

## The intermediate scale

For small δ all four factors are positive. Take logarithms to obtain

```math
k\ln(ce/(ab))+\ln\cosh(k\ln(c/e))>0.
```

Here ln(ce/(ab)) = −(4+o(1))ε by expanding the two factors 1−ε/a and 1−ε/b. Likewise ln(c/e) = (4+o(1))δ. Whenever kδ tends to zero the left side becomes

```math
-(4+o(1))k\epsilon+(8+o(1))k^2\delta^2 .
```

For fixed k the test succeeds if the limiting ratio ε/δ² is below 2k and fails if above it. At equality use the exact test. For a diverging ratio take the neighboring integers of (1±ξ)ε/(2δ²) at fixed 0 < ξ < 1. Both choices have kδ tending to zero and the tests have opposite signs. The log expression divided by k increases with k since ln cosh is strictly convex and vanishes at zero. This proves the claimed asymptotic minimum for the filter by letting ξ decrease to zero.

For example ε = δ to power 3/2 makes a single pair impossible and an order δ to power −1/2 code sufficient. The accepted probability can be extremely small. The [fixed-fidelity recovery bounds](recovery.md) for isotropic noise concern a different operational demand.

## Check the example

Run `python3 verification/check_near_dephasing.py` from the repository root using Python 3.10 or later. The test enumerates accepted physical Pauli strings, compares the resulting Bell probability with the exact filter test and checks the one-to-two qubit transition. The final line is `OK`. The finite test illustrates the argument. The general guarantee follows from the proof.

[Overview](../README.md) · [Worked example](../learning/README.md#near-dephasing) · [Code](../verification/check_near_dephasing.py)
