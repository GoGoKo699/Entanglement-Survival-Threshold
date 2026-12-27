# From quantum channels to noisy memories

John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf), 2018 pre-publication draft, supplies the background for the [milestones](milestones.md). Section numbers refer to that draft.

## Channels and acceptance · M01–M05

In §§2.2.1–2.2.3 a channel acts linearly on operators. Here each qubit undergoes [depolarization with visibility v](../science/README.md). In the subset proof X means the identity map and Y multiplies the identity by the input trace. In Pauli strings the letters denote matrices.

Section 2.3.1 connects measurement effects to probabilities. The trace of an [accepted output](../science/encoding.md) gives the probability of passing both local tests. Dividing its Bell projector expectation by that trace gives the conditional fidelity used here.

## Separability across laboratories · M06–M12

In §§6.1.1–6.1.2 the two parties hold entire registers. Here each may hold many qubits. Exercise 6.1 connects measurement followed by state preparation to entanglement breaking. Its reference system can include every other qubit. Section 6.2.3 explains why a negative partial transpose certifies entanglement.

## From one site to many · M13–M30

The [subset proof](../science/separability.md) applies the measurement description only outside the active sites. Averaging product projectors over phases handles the remaining pair. The [encoding proof](../science/encoding.md) spreads Pauli errors across a block and filters the decoded pair. The [recovery bound](../science/recovery.md) compares one arm with the breaking point. Its likelihood ratio uses hidden errors that neither laboratory observes.

[Prior results](../references/README.md) · [Learning route](README.md)
