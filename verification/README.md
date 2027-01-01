# Reproducing the finite checks

Use Python 3.10 or later. Only the standard library is needed. From the repository root run

```sh
python3 -I verification/check.py
```

The [script](check.py) stops at a failed assertion. It needs neither network access nor random seeds. It uses exact fractions or integer comparisons throughout.

## Independent calculations

1. **Subset identity.** Expand each active and inactive position separately, then check every identity/replacement tensor word through eight sites at four visibilities. This tests signs, multiplicities and the vanishing empty coefficient in the [decomposition](../science/separability.md).
2. **One qubit on each arm.** Compute the partial-transpose determinant from bit transitions on a grid of 13 values per visibility and Schmidt probability. It interpolates linearly in the squared Schmidt imbalance between a Bell input and a product input. This checks the two-qubit boundary on the grid.
3. **Ten-qubit benchmark.** Enumerate the 1,024 phase-free errors of one arm. Verify the 64 cosets, each with 16 elements. Within the zero syndrome distinguish all four logical labels. Multiplying their independent masses on the two arms gives the [example](../science/example.md) without enumerating a million pairs of strings.
4. **Compression.** Count accepted Pauli labels directly after twirling. Compare their visibility with the [compressed map](../science/encoding.md) through eight sites for the three tabulated offsets.
5. **Block sizes.** Find strict crossings with integer powers. S is the last size certified separable. Z and U are the first successes of the simple and sharper filter tests respectively. The order of these two columns is reversed in the [reading table](../science/README.md).

## Expected final lines

```text
One-arm acceptance: 3467/34992
Joint acceptance: 12020089/1224440064
Conditional Bell fidelity: 698113987/1298169612
Compressed visibilities passed for k = 1,...,8 at all three offsets.
 delta     m     S     Z     U
  1/30     n     6    21    21
  1/30     1    20    85    62
 1/100     n    22    68    68
 1/100     1    94   357   283
 1/300     n    67   202   202
 1/300     1   354  1283  1063
```

A finite grid cannot prove a universal statement over inputs. The [separability proof](../science/separability.md) covers arbitrary dimensions of the two active subsystems, and the [probability proof](../science/recovery.md) covers all allowed recovery operations. Neither relies on numerical extrapolation.

[Repository](../README.md)

## [Which approaches to the Pauli boundary are hard?](../science/extension.md)

Run `python3 verification/check_extension.py` from the repository root with Python 3.11 and the standard library. Successful execution ends without an assertion failure. The finite examples exercise the calculation under the assumptions on the linked page. The general conclusion uses the proof there.

## How many transverse errors can a repetition filter tolerate?

[Proof](../science/near-dephasing.md)

Run `python3 verification/check_near_dephasing.py` from the repository root using Python 3.10 or later. The test enumerates accepted physical Pauli strings, compares the resulting Bell probability with the exact filter test and checks the one-to-two qubit transition. The final line is `OK`. The finite test illustrates the argument. The general guarantee follows from the proof.
