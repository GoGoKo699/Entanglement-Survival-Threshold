# How often can the pair be recovered?

Entanglement may survive even when every protocol with appreciable Bell fidelity almost always fails. We bound the chance of success in **one supplied block**, allowing any input and any subsequent local operations and classical communication (LOCC). The success instrument returns one qubit to each party. Include outcome-dependent corrections before scoring. Count every accepted outcome, and define fidelity as the overlap with a fixed Bell state.

Let $`p`$ be the acceptance probability and suppose that, for $`p\gt0`$, conditional fidelity is at least $`1/2+\eta`$ with $`0\lt\eta\lt1/2`$. For **either** arm of size $`k`$, put

```math
b=3\delta/2,\quad x=kb^2,\quad \ell=\ln(1+\eta).
```

Then, writing the positive part as $`y_+=\max(y,0)`$,

```math
p\le\frac{4}{\eta}
\exp\!\left(-\frac{(\ell-x)_+^2}{2x}\right).
```

In particular, a fixed positive probability at fixed margin requires at least order $`1/\delta^2`$ qubits **on each side**. This is a necessary condition. We do not establish sufficiency at that size.

## A comparison with one entanglement-breaking arm

Regard the noise on the chosen arm as a hidden Pauli string. Keep the input, the other arm and the entire protocol fixed, even if designed for the actual noise. Under the true law $`Q`$, each site has identity probability $`(1+b)/2`$. Under the comparison law $`P`$, this probability is $`1/2`$. In both cases the remaining three probabilities are equal.

Replacing just this arm by the comparison law breaks all entanglement across the cut. Even after conditioning on success, a separable state's Bell overlap is at most one half, by Cauchy–Schwarz on product vectors and convexity. The parties have no access to the Pauli string. Revealing it would invalidate this comparison.

For a fixed string $`e`$ let $`a(e)`$ be the chance of acceptance and $`g(e)`$ the joint Bell mass on accepted runs minus $`a(e)/2`$, averaging all other randomness. Thus

```math
|g|\le a/2,\qquad
\mathbb E_P g\le0,\qquad
\mathbb E_Q g\ge\eta p .
```

Write $`L=\ln(Q/P)`$ and let $`T`$ be the event $`|L|\gt\ell`$. Outside it, $`|1-P/Q|\le\eta`$. Splitting the difference of expectations over these two regions yields

```math
\eta p\le\mathbb E_Q[(1-P/Q)g]
\le\frac{\eta p}{2}+\frac{P(T)+Q(T)}2 .
```

This use of the success weight is essential. An unconditional distance estimate alone loses control of rare branches.

## Bounding the tails

With $`K`$ the number of identity sites,

```math
L=K\ln(1+b)+(k-K)\ln(1-b).
```

Each independent summand has range length $`\lambda=\ln((1+b)/(1-b))`$. Write $`h=-(k/2)\ln(1-b^2)`$. The two means are $`-h`$ and $`-h+kb\lambda/2`$. The latter lies between zero and $`h`$ by nonnegativity of relative entropy and $`b\lambda/2\le-\ln(1-b^2)`$. For the last inequality compare the power series in $`b^2`$, whose coefficients are $`1/(2j-1)`$ and $`1/j`$ for $`j\ge1`$.

Hoeffding's inequality under each law gives

```math
p\le\frac4\eta
\exp\!\left(-\frac{2(\ell-h)_+^2}{k\lambda^2}\right).
```

Use $`h\le x/[2(1-b^2)]`$, $`\lambda\le2b/(1-b^2)`$ and $`\ell b^2\le x/2`$. These imply $`(1-b^2)(\ell-h)\ge\ell-x`$, proving the stated bound.

## What even arbitrarily rare flags cannot do

Let $`F`$ be the conditional Bell overlap. The accepted Bell mass and its nonnegative complementary mass are ordered under $`P`$, with the former no larger. Under $`Q`$ they change by factors between $`(1-b)^k`$ and $`(1+b)^k`$. Consequently

```math
F\le\frac{1}{1+((1-b)/(1+b))^k}.
```

Thus a small arm with $`k\delta\to0`$ precludes **any fixed margin** above one half, regardless of the size of the other arm. The [unequal-block result](README.md) concerns the first surviving entanglement, whose accessible margin can shrink to zero.

## Matching exponential order at balanced onset

Take $`m=n=k=\lceil C/\delta\rceil`$ at fixed $`C\gt0`$. Here $`x\sim 9C\delta/4`$, so the upper bound is exponentially small in $`1/\delta`$.

For the [encoded protocol](encoding.md), $`u_k\to U=\exp(3C/2)`$. Choose $`C`$ large enough that

```math
\frac{1+3(U/(U+2))^2}{4}\gt\frac12+\eta .
```

For all sufficiently small offsets there is a fixed pair of encoders meeting the target. Every all-identity error pattern passes, so success is at least $`((1+b)/2)^{2k}`$. Thus the optimum over all states and LOCC protocols is $`\exp[-\Theta(1/\delta)]`$ for this regime. The optimal exponent and the smallest sufficient constant remain open. For smaller constants the target can be impossible.

[Model and bounds](README.md) · [Worked example](example.md) · [Related results](../references/README.md)
