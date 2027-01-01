# How large must the two memories be?

A source can prepare an arbitrary state of $`m+n`$ labeled qubits. Alice gets $`m`$ and Bob gets $`n`$. Every qubit independently undergoes the same channel

```math
D_v(M)=vM+(1-v)\mathrm{Tr}(M)I/2,\qquad v=1/3+\delta .
```

The source may know the noise strength. All systems carrying its quantum state go through the noise. No error records, interventions during storage, protected references or preshared entanglement are available. The question is whether some output is entangled **across Alice and Bob**. Inside each laboratory, the qubits may be entangled freely.

At visibility $`1/3`$, the channel measures one uniformly chosen Pauli axis and prepares the observed eigenstate. Lower nonnegative visibility adds depolarization. Even a single arm subject to such noise makes the joint output separable. At visibility one the channel is perfect. We study $`0\lt\delta\lt 2/3`$.

## Two finite tests

Let

```math
s=\frac{2v}{1-v},\qquad z=\frac{1+3v}{2},\qquad
u_k=\frac{z^k-2^{-k}}{1-(z/2)^k}.
```

For positive integers $`m,n`$ the following statements hold.

* **Every output is separable** if $`(s^m-1)(s^n-1)\le 3`$. The [proof](separability.md) rewrites each product of local noise maps as a positive sum over subsets of qubits.
* **Some output is entangled** if $`(u_m-1)(u_n-1)\gt 3`$. A [pair of encoders and local filters](encoding.md) produces a two-qubit pair with Bell overlap above one half. The original output therefore already has negative partial transpose. Replacing $`u_k`$ by $`z^k`$ gives a simpler sufficient condition because $`u_k\ge z^k`$.

For one qubit per side, $`u_1=s`$. The tests meet at $`3v^2=1`$, the known [two-qubit boundary](../references/README.md). In larger systems the gap is real **between the bounds**. We do not identify it with a physical phase. Extra carriers can be prepared independently and discarded, so existence is monotone in either block size.

## Equal blocks

Write $`k_*`$ for the least size per side allowing any entangled output. With $`B=1+\sqrt{3}`$,

```math
\left\lfloor\frac{\ln B}{\ln s}\right\rfloor+1
\le k_*\le
\left\lfloor\frac{\ln B}{\ln z}\right\rfloor+1 .
```

Both integer endpoints follow from the strict crossing of a product test. Since $`\ln s\sim 9\delta/2`$ and $`\ln z\sim 3\delta/2`$, the size is of order $`1/\delta`$. The lower and upper leading coefficients differ by a factor of three. The same order holds if one insists on extracting a negative-partial-transpose pair with positive probability.

## Unequal blocks

Fix the smaller size $`m`$, possibly varying with the noise. For a base $`a\gt1`$, set

```math
L_a(m)=\frac{\ln(1+3/(a^m-1))}{\ln a}.
```

The least second size allowing entanglement lies between $`\lfloor L_s(m)\rfloor+1`$ and $`\lfloor L_z(m)\rfloor+1`$ when unrestricted by ordering. If the second size must be at least $`m`$, take the maximum of each endpoint with $`m`$.

As $`\delta\to0`$ and $`m\delta\to0`$, both bases satisfy $`a^m-1\sim m\ln a`$. The numerator is $`\ln(1/(m\delta))+O(1)`$. Consequently

```math
n_*=\Theta\!\left(\frac{\ln(1/(m\delta))}{\delta}\right).
```

With one qubit on Alice's side, Bob needs the extra logarithm. The product test explains why. Alice's excess above the breaking point vanishes linearly. Bob must accumulate an exponentially growing factor large enough to compensate.

## What the bounds say at finite size

Each entry counts qubits on Bob's side. The first numerical column is the last size the separability proof covers. The next is the first size the exact averaged filter certifies. The final column uses the simpler exponential condition.

| Offset | Alice | Separable through | Filter works at | Simple test |
|---|---|---:|---:|---:|
| 1/30 | same as Bob | 6 | 21 | 21 |
| 1/30 | one | 20 | 62 | 85 |
| 1/100 | same as Bob | 22 | 68 | 68 |
| 1/100 | one | 94 | 283 | 357 |
| 1/300 | same as Bob | 67 | 202 | 202 |
| 1/300 | one | 354 | 1063 | 1283 |

The [integer checks](../verification/README.md) avoid rounding at the strict boundary. A [fixed ten-qubit example](example.md) can succeed before the averaged test. A separate [recovery bound](recovery.md) explains how much the probability of a useful outcome can cost.

[Repository](../README.md) · [Learning route](../learning/README.md) · [Prior work](../references/README.md)

## [Which approaches to the Pauli boundary are hard?](extension.md)

Balanced Pauli memories need Θ(1/δ) qubits per arm near the interior of an entanglement-breaking face, while a single pair suffices along the dephasing edge.

## [How many transverse errors can a repetition filter tolerate?](near-dephasing.md)

Near a dephasing edge a repetition filter preserves entanglement in blocks of order the transverse error divided by the squared boundary excess, even when a single pair fails.
