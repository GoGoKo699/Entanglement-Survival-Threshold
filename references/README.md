# Where the bounds come from

The [bibliography](sources.bib) uses preprint identifiers and first posting years for arXiv entries. The comparisons below concern the assumptions needed in the proofs.

## Noise on all carriers

[Moravčíková and Ziman](https://arxiv.org/abs/1006.2502) distinguish destruction of internal entanglement from destruction of entanglement with an untouched reference. [Filippov, Rybár and Ziman](https://arxiv.org/abs/1110.3757), Section III, give the product-of-visibilities criterion for a qubit on each side. [Filippov, Melnikov and Ziman](https://arxiv.org/abs/1310.4790), Section VI and Table I, use entanglement-breaking components to certify multipartite separability, including small-system bounds. Full separability and separability across one specified cut are different targets.

[Lami and Huber](https://arxiv.org/abs/1603.02158), Theorem 7 and Corollary 8, give the exact condition for one depolarizer per whole system. Our [proof](../science/separability.md) includes the relevant criterion and applies it after a positive decomposition over active subsets. This extra step controls independent site noise for every input. Twirling the original product channel would only show what happens on average over encoders.

[Müller-Hermes, Reeb and Wolf](https://arxiv.org/abs/1502.05630), Theorem 5, connect local annihilation to tensor-stable positivity. [Christandl, Müller-Hermes and Wolf](https://arxiv.org/abs/1807.01266), Lemma III.2, give a qualitative all-powers implication when the input or output dimension is two. [Müller-Hermes](https://arxiv.org/abs/1805.11570), Theorem 4.5, treats decomposability of tensor products. A failure of decomposability alone does not imply a negative output. Here we bound the number of carriers on each side needed to leave the all-input separable region.

## Error detection and its price

[Hein, Dür and Briegel](https://arxiv.org/abs/quant-ph/0408165), Section VI C, analyze lifetimes of encoded entanglement under decoherence. [Gu et al.](https://arxiv.org/abs/2502.09483), end matter Lemma 1, give the passive scrambling acceptance and target masses. For one retained pair their formulas reproduce the single-arm calculation in the Choi picture. [Sommers et al.](https://arxiv.org/abs/2510.07396), Section V and supplement, analyze the detection transition for Haar-random codes. Their zero-rate Pauli error threshold of one half corresponds to visibility one third here.

The [filter](../science/encoding.md) uses that existing coding mechanism independently on both arms. The quantitative comparison here pairs its existence bound with universal separability, including the logarithmic cost of unequal sizes. A [separate probability bound](../science/recovery.md) applies to all allowed protocols, including ones without a code projection. Its concentration step uses [Hoeffding's inequality](https://doi.org/10.1080/01621459.1963.10500830), Theorem 2. The [central-source capacity problem](https://arxiv.org/abs/2411.04977) of Chen et al. concerns asymptotic rates. Our probability counts a single supplied block.

The related [entanglement swapping problem](https://github.com/GoGoKo699/Entanglement-Swapping-Horizon/blob/b8ee7ba65d0b7ece730dfb0c5c8bc5473bb04ee9/science/model.md) allows rare outcomes along a chain with one pair per link. Here parallel carriers and a joint source input are essential.

## Tools behind the example

The [five-qubit code](https://arxiv.org/abs/quant-ph/9602019) is used in the stabilizer convention of [Gottesman, Table 3.2](https://arxiv.org/abs/quant-ph/9705052). See [Aaronson and Gottesman](https://arxiv.org/abs/quant-ph/0406196) for Clifford circuit synthesis. [Peres](https://arxiv.org/abs/quant-ph/9604005) and the [Horodeckis](https://arxiv.org/abs/quant-ph/9605038) supply the partial-transpose test and its sufficiency on the two-qubit block used in the GHZ comparison. The [textbook bridge](../learning/bridge.md) locates the prerequisites in Watrous.

[Model and results](../science/README.md) · [Repository](../README.md)
