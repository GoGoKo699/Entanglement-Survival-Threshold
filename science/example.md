# Ten qubits that beat the GHZ input

Set $`v=4/9`$. A bare Bell pair has output overlap $`(1+3v^2)/4=43/108`$ and is separable. Encoding each half in the [five-qubit perfect code](../references/README.md) gives an entangled output, even though a ten-qubit GHZ state loses its entanglement across the same split.

## The local test

Use the common positive eigenspace of `XZZXI`, `IXZZX`, `XIXZZ` and `ZXIXZ`. Logical Pauli representatives are `XXXXX` and `ZZZZZ`. Prepare an encoded Bell pair in these logical bases. Alice and Bob measure their four generators after storage and accept only if **all eight** signs are positive. Then they decode.

The identity error at each site has probability $`a=7/12`$. Each other Pauli has probability $`c=5/36`$. A Pauli survives the local projection exactly when it commutes with every generator. The [enumerator](../verification/check.py) groups these 64 strings by logical action, ignoring phases.

| Logical action | Weight 0 | Weight 3 | Weight 4 | Weight 5 |
|---|---:|---:|---:|---:|
| Identity | 1 | 0 | 15 | 0 |
| Each of X, Y, Z | 0 | 10 | 0 | 6 |

The accepted masses for identity and for each other logical Pauli are respectively

```math
A=a^5+15ac^4,\qquad B=10a^2c^3+6c^5.
```

A Bell pair is preserved up to phase whenever the two logical labels match, even if both are nonidentity. Independence gives

```math
\begin{aligned}
p&=(A+3B)^2=\frac{12020089}{1224440064},\\
F&=\frac{A^2+3B^2}{p}=\frac{698113987}{1298169612}.
\end{aligned}
```

About **0.982%** of the attempts pass. Their Bell overlap is **53.777%**. The success flag is local to the two laboratories and cannot create entanglement. In fact the original output has negative partial transpose. Ignoring matching nonidentity errors would give roughly 51.06%, which would pass a threshold-only check while getting the fidelity wrong.

## Why a ten-qubit GHZ state fails

Compare the equal superposition of all zeroes and all ones. Its sole off-diagonal pair is reduced by $`v^{10}`$. Transposing Bob's five sites moves this pair to the span of the two strings with five zeroes on one side and five ones on the other. The resulting block has diagonal and off-diagonal entries

```math
d=\left(\frac{1-v^2}{4}\right)^5,\qquad w=\frac{v^{10}}{2}.
```

Here $`5v^2\lt1`$ implies $`d\gt w`$. All other entries of the partial transpose are diagonal and nonnegative. In the original output, the only coherences are within the local two-level subspaces spanned by the all-zero and all-one strings. That two-qubit block is separable by the positive-partial-transpose criterion, and the rest is a diagonal mixture of product states.

This example also shows why the averaged encoder bound is only sufficient. At this visibility $`u_5\approx2.284`$, below $`1+\sqrt3`$. A specific code already succeeds.

[Model and bounds](README.md) · [How to reproduce the counts](../verification/README.md)
