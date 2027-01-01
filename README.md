# Entanglement survival under local noise

**How many qubits does it take to keep any entanglement alive when every qubit is close to losing it?**

At visibility $`1/3`$, independent depolarization breaks entanglement with any reference. Increase the visibility to $`1/3+\delta`$. Now even a very small improvement can rescue entanglement, provided the two laboratories have enough qubits. How they divide the qubits matters.

| Arrangement | Size needed as the offset tends to zero |
|---|---|
| Equal memories | $`\Theta(1/\delta)`$ qubits each |
| One qubit at Alice | $`\Theta(\ln(1/\delta)/\delta)`$ qubits at Bob |

These orders locate the **first possible survival** across the two laboratories. Below the proved lower bounds, every input gives a separable output. The matching upper bounds come from encoding a Bell pair and locally testing for errors. [Finite bounds and proofs](science/README.md)

## Which approaches to the Pauli boundary are hard?

In the interior of a Pauli face the balanced survival cost stays of order 1/δ, where δ now denotes the largest error probability minus one half. On a dephasing edge one pair can survive at every positive offset. [Derivation and limits](science/extension.md) · [Finite check](verification/check_extension.py)

## What does survival buy?

At visibility $`4/9`$, a bare Bell pair and a ten-qubit GHZ state shared equally both become separable. Encode each half of the Bell pair in the five-qubit perfect code instead. [The two syndrome tests](science/example.md) pass together in **0.982%** of attempts. Their accepted pair has **53.777% Bell fidelity**, above the separable limit of 50%.

That small probability reflects a general obstacle. On equal blocks of size $`\lceil C/\delta\rceil`$ for a sufficiently large fixed constant, the best probability of meeting a fixed Bell fidelity target strictly between 50% and 100% is $`\exp[-\Theta(1/\delta)]`$. The [probability bound](science/recovery.md) covers arbitrary input states and local recovery with classical communication. Every qubit passes through the noise and no error flags are supplied.

## Reading and reproduction

* [Why every input can fail](science/separability.md) gives the separable decomposition for independent noise on unequal blocks.
* [How one pair survives](science/encoding.md) calculates both the accepted state and its probability.
* [Learning route](learning/README.md) connects [thirty questions](learning/milestones.md) to a [textbook bridge](learning/bridge.md).
* [Related work](references/README.md) identifies the earlier channel criterion and error detection protocols.
* [Verification](verification/README.md) explains the finite checks. Run them from the repository root with Python 3.10 or later.

```sh
python3 -I verification/check.py
```

The leading size constants, the optimal success exponent and the size sufficient for a constant chance of recovery remain open here. The results concern one noisy block and one specified partition.

## How many transverse errors can a repetition filter tolerate?

Near a dephasing edge a repetition filter preserves entanglement in blocks of order the transverse error divided by the squared boundary excess, even when a single pair fails.

[Derivation and scope](science/near-dephasing.md) · [Worked example](learning/README.md#near-dephasing) · [Finite check](verification/check_near_dephasing.py)

## Purpose

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
