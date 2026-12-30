# Which approaches to the Pauli boundary are hard?

Take independent copies on both arms of a qubit Pauli channel. Relabel the largest error as the identity by a fixed correction. Its probability is f = 1/2 + δ. Here δ measures an excess **probability**, so the corresponding depolarizing visibility excess is 4δ/3. Suppose each of the other probabilities is at least a fixed ε positive. As δ decreases to zero, the least balanced block length for any output entanglement is Θ(1/δ). Constants may depend on ε. Arbitrary joint inputs across sites are allowed.

## The direct code

The [Clifford argument](encoding.md) only needs the probability fᵏ that a length k arm has no error. Every other string becomes uniform on nonidentity Paulis under the average. Thus the conditional visibility is at least zᵏ/(zᵏ+2) with z = 1+2δ. Take k so that zᵏ exceeds 4. The product of the two visibilities exceeds 1/3. The averaged accepted state is entangled. At least one pair of fixed encoders has an entangled branch, since mixing unnormalized separable branches preserves separability. Nonzero probability suffices here.

## Strip off a measured part of the noise

Fix c = ε. For δ below c/2 write the probability vector as c times the isotropic vector with identity mass 1/2 + δ/c plus (1−c) times a vector b. The three subtracted masses are at most c/6 apiece, and b has identity mass 1/2. Its other entries sum to 1/2. In fact b implements a mixture of three complete dephasings with weights twice those entries. Each is a measurement followed by local preparation.

Expand this mixture independently at every site. Conditional on the pattern and on all measurement results, the prepared systems are local products and the remaining systems start in some possibly entangled conditional state. The isotropic channels on those systems are independent of the outcomes by linearity and disjoint support. Pad each remaining arm locally to k sites, then trace out the padding. The [balanced separability theorem](separability.md) applies before that trace at visibility 1/3 + 4δ/(3c). It guarantees separability when k is below a sufficiently small constant times c/δ. Restoring the prepared systems and forgetting the outcomes preserves separability.

## Why a fixed margin matters

Choose just I and Z with probabilities 1/2 ± δ. The coherence of a Bell pair is multiplied by (2δ)² after both arms. The partially transposed state has a negative eigenvalue −2δ². A fixed positive isotropic component cannot be subtracted when the X and Y probabilities vanish. No classification of all intermediate approaches is implied.

See [the background on survival and error detection](../references/README.md) for the isotropic comparison.

[Project overview](../README.md) · [Reproduction](../verification/check_extension.py)
