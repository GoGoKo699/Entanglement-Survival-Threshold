# Getting a pair through two noisy blocks

An ordinary Bell pair loses its entanglement when the product of the two visibilities falls to one third. Local error detection can improve both visibilities on accepted trials. The essential cost is that both detectors must accept.

## One arm

Start with one half of $`|\Phi\rangle=(|00\rangle+|11\rangle)/\sqrt2`$ and $`k-1`$ clean qubits in state zero. Choose a uniform Clifford on these $`k`$ qubits, apply it, send every qubit through the noise and invert the same Clifford at the receiving end. Measure the last $`k-1`$ qubits in the computational basis. Keep the first qubit only for the all-zero outcome. The source and receiver agree on the encoder before transmission.

This is the single-logical-qubit version of a [known random error detection calculation](../references/README.md). We include the normalization because a successful branch is the observable here.

The physical error is identity with probability $`f=(1+3v)/4`$ and each nonidentity Pauli with probability $`(1-v)/4`$. Put $`d=2^k`$ and $`h=f^k`$. Conjugating a fixed nonidentity string by a uniform Clifford makes it uniform among the $`d^2-1`$ nonidentity strings, ignoring phases. Indeed single-qubit Clifford gates rotate the occupied sites to a common Pauli axis, and controlled gates and swaps reduce the support to any chosen site. Transitivity gives uniformity.

A uniform average over **all** Pauli conjugations replaces the state by the maximally mixed state. Separating the identity term gives the averaged decoded channel before measurement,

```math
M\longmapsto q M+(1-q)\mathrm{Tr}(M)I_d/d,
\qquad q=\frac{d^2h-1}{d^2-1}.
```

Projection compresses the identity on the output to a two-dimensional identity. The unnormalized accepted map on the logical qubit is

```math
T_k(M)=qM+\frac{1-q}{d}\mathrm{Tr}(M)I_2 .
```

Its trace multiplier and conditional visibility are

```math
A_k=q+\frac{2(1-q)}{d},\qquad
r_k=\frac{q}{A_k}=\frac{u_k}{u_k+2}.
```

Here $`u_k=dq/(1-q)=(z^k-1/d)/(1-z^k/d)`$ with $`z=2f`$. Subtracting $`z^k`$ gives $`(z^{2k}-1)/(d-z^k)\ge0`$. At one site the acceptance is certain and $`r_1=v`$.

## Two arms

Use independent Clifford choices. Average the **unnormalized** accepted states, so that each code is weighted by its actual success frequency. The joint probability is $`A_m A_n`$. Conditional on both flags the state is

```math
r_{m}r_{n}|\Phi\rangle\langle\Phi|+(1-r_{m}r_{n})I_4/4 .
```

Its Bell overlap is $`F=(1+3r_{m}r_{n})/4`$. Its partial transpose has antisymmetric eigenvalue $`1/2-F`$. In particular,

```math
F\gt\frac12
\quad\Longleftrightarrow\quad
3r_{m}r_{n}\gt1
\quad\Longleftrightarrow\quad
(u_m-1)(u_n-1)\gt3 .
```

For any target overlap, subtract the target times the success probability from the joint probability of success and a Bell projection. If this difference is positive on average, at least one fixed code pair has positive difference. The Bell projection defines the score and need not be implemented by the two parties. A positive partial transpose would be preserved by every local filter, since partial transposition conjugates Bob's Kraus matrices. Thus an accepted negative eigenvalue certifies entanglement before filtering.

## Cost per attempt

The input is one Bell pair and $`m+n-2`$ initialized qubits. The receivers need the two circuit descriptions, inverse circuits, local measurements and acceptance flags. A Clifford can be synthesized using a quadratic number of elementary gates by eliminating one conjugate Pauli pair at a time. The code ensemble gives an existence proof and a randomized protocol. It supplies no efficient deterministic search for the best fixed pair. Only physical transmission is noisy in this model.

When $`k\delta`$ tends to a fixed positive constant as $`\delta\to0`$, $`z^k`$ tends to a finite constant, so $`A_k=(z^k+2+o(1))2^{-k}`$. Discarding the failed trials would hide an exponential cost. The [next result](recovery.md) gives a bound that also applies to other inputs and decoders.

[Model and bounds](README.md) · [Five-qubit example](example.md)
