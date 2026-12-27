# Why every input can fail

A random encoding can show that one state survives. To prove that **no state** survives, we must keep the full tensor product of the physical channels. It multiplies a Pauli string of weight $`j`$ by $`v^j`$. Replacing this by a common multiplier erases the distinction between different weights.

We will reduce the problem to the known [Lami–Huber criterion](../references/README.md) on smaller pairs of systems. A positive sum lets us certify separability for the entire output.

## A positive expansion over subsets

On one qubit use the three maps

```math
X(M)=M,\qquad Y(M)=\mathrm{Tr}(M)I,\qquad E=X+Y .
```

Here $`X`$ denotes the identity **map**. The channel $`E/3`$ measures a uniformly random Pauli axis and prepares the observed eigenstate. This follows by checking the identity and the three Pauli matrices. In particular, it breaks entanglement with every external system.

For $`s=2v/(1-v)\gt1`$, the channel is $`(sX+Y)/(s+2)`$. Suppress this positive normalization. On a block of $`k`$ qubits put

```math
P=(sX+Y)^{\otimes k},\quad t=s^{-k},\quad
H=\frac{P-tJP}{1-t^2},
```

where $`J`$ exchanges the symbols $`X,Y`$ at every site in the tensor expansion. This is a formal linear involution. It fixes $`E`$ and gives $`P=H+tJH`$.

Expand the two powers using $`sX+Y=E+(s-1)X`$ and $`X+sY=sE-(s-1)X`$. The coefficient in $`H`$ of a particular subset of $`j`$ identity maps with $`E`$ everywhere else is

```math
c_j=\frac{(s-1)^j}{1-t^2}\left(1-(-1)^j s^{-j}\right).
```

It vanishes for the empty subset and is positive otherwise. For a subset $`S`$, a subscript means a tensor product over its sites. We have proved

```math
P=\sum_{S\ne\varnothing} c_{|S|}
 (X_S+tY_S)\otimes E_{S^c}.
```

The key point is that $`Y_S`$ takes the trace and supplies the identity on the **entire** chosen subsystem. The coefficient $`t`$ is determined by the original block size, independent of the chosen subset.

## The two remaining systems

Use the expansion separately for Alice and Bob. Fix a pair of subsets and condition on every measure-and-prepare outcome outside them. This leaves an arbitrary positive operator on the active pair, tensored with prepared local states. Zero-probability outcomes contribute nothing. Up to scale the remaining maps are

```math
(aX+Y)\otimes(bX+Y),\qquad a=s^m,\quad b=s^n ,
```

now on the two active dimensions. The following direct argument proves the sufficient part of the whole-system criterion, including unequal dimensions.

By convexity it suffices to use a normalized pure state in Schmidt bases, $`|\psi\rangle=\sum_i\sqrt{\lambda_i}|ii\rangle`$. Write $`\rho=|\psi\rangle\langle\psi|`$. The output is

```math
I\otimes I+a\rho_A\otimes I+bI\otimes\rho_B+ab\rho .
```

Set $`r=(1+a)/(2+a+b)`$. Average projectors onto the following unnormalized product vectors, using independent uniform phases for the Schmidt labels.

```math
\left(\sum_i e^{i\theta_i}\lambda_i^{r/2}|i\rangle\right)
\otimes
\left(\sum_j e^{-i\theta_j}\lambda_j^{(1-r)/2}|j\rangle\right).
```

The surviving phase cancellations come from the diagonal matrix elements and from the coherences between matched labels. Counting their intersection once gives a separable operator

```math
W=\rho+\sum_{i\ne j}\lambda_i^r\lambda_j^{1-r}|ij\rangle\langle ij|.
```

Subtract $`abW`$ from the output. The remainder is diagonal in a product basis. For distinct Schmidt labels, $`\lambda_i+\lambda_j\le1`$ and the weighted arithmetic–geometric mean inequality give

```math
\begin{aligned}
1+a\lambda_i+b\lambda_j
&\ge (1+a)\lambda_i+(1+b)\lambda_j\\
&\ge (2+a+b)\lambda_i^r\lambda_j^{1-r}.
\end{aligned}
```

Thus every entry stays nonnegative if $`ab\le2+a+b`$. Matched labels and basis states outside the Schmidt support require no subtraction beyond the pure-state term. Adding back the separable part proves the claim.

For comparison, a rank-two Bell input in these **whole-system** maps gives partial-transpose expectation $`1+(a+b-ab)/2`$ on the antisymmetric vector. This proves necessity there. The original product channel averages over many different active subsystems, so that necessity does not transfer back to it.

## Conclusion

For $`(s^m-1)(s^n-1)\le3`$ every conditional term is separable. Restoring the measured sites, summing the positive terms and normalizing preserve separability across the specified cut. This covers mixed inputs and rules out even arbitrarily rare entangled branches of subsequent local operations and classical communication.

[Model and bounds](README.md) · [How an encoded pair survives](encoding.md)
