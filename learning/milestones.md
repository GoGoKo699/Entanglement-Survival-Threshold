# Thirty questions about entanglement under local noise

Parentheses give dependencies and [Watrous](bridge.md) background. Links lead to project arguments. [Reading guide](README.md)

## Phase I · Background and preliminaries

**M01 · What does visibility v measure?** (Entry, §2.2.1)
The [channel](../science/README.md) preserves trace and scales traceless qubit operators by v.

**M02 · Why keep the trace in the replacement map?** (M01, §2.2.3)
On [correlated inputs](../science/separability.md), this map returns the local identity tensored with the remaining sites’ reduced state.

**M03 · Which Pauli probabilities produce this contraction?** (M01, §2.2.2)
The identity has mass (1+3v)/4 and each other Pauli has mass (1−v)/4. These are the [physical error weights](../science/encoding.md).

**M04 · Where does a filter record its success probability?** (M02, §2.3.1)
The unnormalized output’s trace gives the [denominator of conditional fidelity](../science/encoding.md).

**M05 · Why can a local filter certify earlier entanglement?** (M04, §6.1.2)
Product filters preserve positive sums of product operators, even on a single branch. This validates [postselection as evidence](../science/encoding.md).

**M06 · What happens at visibility one third?** (M01, M02, Ex. 6.1)
Measuring a random Pauli axis and preparing the observed eigenstate realizes the [boundary channel](../science/README.md), separating that site from any reference.

**M07 · What survives conditioning on several such outcomes?** (M05, M06, Ex. 6.1)
Each branch leaves a positive operator on the remaining sites. Measuring a whole arm gives the [separable reference experiment](../science/recovery.md).

**M08 · How does partial transpose detect entanglement?** (M05, §6.2.3)
Transposing one factor preserves positivity of every product term. A negative eigenvalue therefore certifies [survival across the cut](../science/README.md).

**M09 · Why is one half the Bell benchmark?** (M04, M05, §6.1.1)
Product states have Bell overlap at most one half. Convexity extends the [witness](../science/recovery.md) to all separable states.

**M10 · What happens when both Bell halves are noisy?** (M03, M09, §2.2.3)
Independent visibilities q₁ and q₂ multiply. The Bell overlap (1+3q₁q₂)/4 [exceeds one half](../science/encoding.md) exactly when q₁q₂ exceeds one third.

**M11 · Can another input beat the two-qubit threshold?** (M08, M10, §6.2.3)
The [central block determinant after partial transpose](../verification/README.md) interpolates between product and Bell inputs even at unequal visibilities. For two qubits, positive partial transpose implies separability.

**M12 · Why can larger arms change the answer?** (M07, M11, §6.1.1)
All carriers face independent noise. A [universal bound](../science/README.md) covers every correlated input. Survival requires one entangled output.

## Phase II · Narrative and innovation

**M13 · How does a tensor power split into active sets?** (M02, M06, M12, §2.2.3)
With s = 2v/(1−v), exchanging identity and replacement fixes their sum. Pairing the two expansions gives a [common replacement coefficient](../science/separability.md) across active sets.

**M14 · Why is the expansion positive?** (M13, §6.1.1)
The empty set’s coefficient vanishes. Elsewhere the correction has magnitude below one, permitting [branchwise reasoning](../science/separability.md).

**M15 · Which inputs reach the active blocks?** (M07, M14, §2.3.1)
Each [active block map](../science/separability.md) combines identity and replacement. The conditioned input can be arbitrary, even across unequal dimensions.

**M16 · How can product states reproduce Schmidt coherences?** (M05, M15, §6.1.1)
Opposite local phases preserve matched coherences under averaging. Accounting for the extra diagonal terms gives a [separable decomposition](../science/separability.md).

**M17 · When do all active branches become separable?** (M14, M16, §6.1.1)
With a and b equal to s raised to the respective arm sizes, the diagonal weights suffice when (a−1)(b−1) ≤ 3. Summing yields [universal separability](../science/separability.md). Necessity for an individual branch need not survive summation.

**M18 · What does random Clifford encoding preserve?** (M03, M12, §2.2.2)
Conjugation fixes the identity and spreads the other errors uniformly. The [averaged block channel](../science/encoding.md) depends on the no-error mass, a product of factors z/2 with z = (1+3v)/2.

**M19 · What does projection onto zero auxiliaries cost?** (M04, M18, §2.3.1)
Projecting the maximally mixed state of dimension d onto two logical levels retains probability 2/d. This determines both [success and logical visibility](../science/encoding.md).

**M20 · Why average before conditioning?** (M04, M10, M19, §2.3.1)
Weighting by acceptance gives the [Bell overlap](../science/encoding.md) for independently averaged logical channels.

**M21 · How does an average give a fixed code?** (M05, M20, §6.1.2)
A positive mean unnormalized witness requires a positive summand. Its encoder pair provides a [finite survival construction](../science/encoding.md).

**M22 · Which five-qubit errors pass the syndrome test?** (M03, M19, §2.3.1)
The zero syndrome selects four logical cosets forming the normalizer. Matching the two accepted labels gives the [exact conditional fidelity](../science/example.md).

**M23 · What does the example distinguish at v = 4/9?** (M08, M11, M22, §6.2.3)
About 0.982% of attempts pass, with 53.777% Bell overlap. The bare pair and balanced ten-qubit GHZ state are [separable](../science/example.md).

**M24 · What do the finite-size columns certify?** (M17, M21, §6.1.1)
The [table](../science/README.md) includes equality for separability and uses [strict comparisons](../verification/README.md) for both encoder tests.

**M25 · How large must equal arms be?** (M24, Ex. 6.1)
As δ = v−1/3 tends to zero, log s and log z vanish linearly. The bounds give [inverse-linear growth](../science/README.md) with different constants.

**M26 · What if one arm grows slowly?** (M25, Ex. 6.1)
When mδ tends to zero, the other arm incurs an [extra logarithmic factor](../science/README.md) in 1/(mδ).

**M27 · Can a huge second arm guarantee a fixed Bell margin?** (M03, M07, M26, Ex. 6.1)
Resetting just the smaller arm to visibility one third bounds [Bell odds](../science/recovery.md). If mδ vanishes, even rare successes lose every fixed margin.

**M28 · How rare are large likelihood changes?** (M25, M27, §2.2.2)
Only the changed arm’s identity count enters the likelihood ratio. [Hoeffding’s inequality](../science/recovery.md) controls both laws’ tails.

**M29 · Why does a fixed Bell margin constrain acceptance?** (M09, M28, §6.1.1)
The reference witness has nonpositive mean. Comparing accepted weights shows that fixed positive success needs [at least order 1/δ² qubits per arm](../science/recovery.md).

**M30 · How often can equal memories yield a useful pair?** (M17, M21, M25, M26, M29, §6.1.2)
At ⌈C/δ⌉ qubits per arm, sufficiently large fixed C allows the target margin. Error-free runs pass, matching the [exponential cost](../science/recovery.md) for one batch. Many-batch rates remain outside the result.

## Apply the final milestone

Compare two independent dephasing channels on Bell coherence with the isotropic channel of the same identity probability. Locate the failed step in the interior-mixture argument.

[Compare with the derivation](../science/extension.md) · [Reproduce a finite case](../verification/check_extension.py)
