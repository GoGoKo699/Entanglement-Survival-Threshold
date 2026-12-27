#!/usr/bin/env python3
"""Exact finite checks for local qubit depolarization. Run with python3 check.py."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product

DELTAS = (F(1, 30), F(1, 100), F(1, 300))


def check_active_sets():
    """Compare every tensor word in X and Y, with E = X + Y."""
    for v in (F(1, 3) + DELTAS[-1], F(4, 9), F(1, 2), F(9, 10)):
        s = 2 * v / (1 - v)
        for k in range(1, 9):
            t = s ** (-k)
            coeff = [
                (s - 1) ** j * (1 - t * (-1) ** j * s ** (k - j)) / (1 - t**2)
                for j in range(k + 1)
            ]
            assert coeff[0] == 0 and all(c > 0 for c in coeff[1:])
            # A set bit marks X. For active set A and any subset B of
            # its complement, the two terms have X sets A union B and B.
            weights = [F(0)] * (1 << k)
            full = (1 << k) - 1
            for active in range(1, 1 << k):
                c = coeff[bin(active).count("1")]
                complement = full ^ active
                subset = complement
                while True:
                    weights[active | subset] += c
                    weights[subset] += t * c
                    if subset == 0:
                        break
                    subset = (subset - 1) & complement
            assert weights == [s ** bin(mask).count("1") for mask in range(1 << k)]
    print("All X,Y words for k = 1,...,8 at four visibilities passed.")


def check_qubit_threshold():
    """Test the 01,10 block after partial transpose for Schmidt weight x."""
    grid = [F(i, 12) for i in range(13)]
    for a, b in product(grid, repeat=2):
        p = a * b
        determinants = []
        for x in grid:
            # Diagonal entries from the two classical bit transitions.
            d01 = (x * (1 + a) * (1 - b) + (1 - x) * (1 - a) * (1 + b)) / 4
            d10 = (x * (1 - a) * (1 + b) + (1 - x) * (1 + a) * (1 - b)) / 4
            det = d01 * d10 - p**2 * x * (1 - x)
            h2 = (2 * x - 1) ** 2
            assert 16 * det == ((1 - h2) * (1 - 3 * p) * (1 + p)
                                + h2 * (1 - a**2) * (1 - b**2))
            determinants.append(det)
        assert (min(determinants) >= 0) == (3 * p <= 1)
    print("The q1*q2 <= 1/3 criterion passed on a 13 x 13 x 13 grid.")


GENERATORS = ("XZZXI", "IXZZX", "XIXZZ", "ZXIXZ")
LOGICAL_X, LOGICAL_Z = "XXXXX", "ZZZZZ"


def anticommutes(a, b):
    return sum(x != y and x != "I" and y != "I" for x, y in zip(a, b)) % 2


def multiply(a, b):
    """Pauli multiplication modulo phase, using two bits per site."""
    labels = "IXZY"
    return "".join(labels[labels.index(x) ^ labels.index(y)] for x, y in zip(a, b))


def check_five_qubit_code():
    stabilizer = {"IIIII"}
    for generator in GENERATORS:
        assert all(not anticommutes(generator, h) for h in stabilizer)
        stabilizer |= {multiply(generator, h) for h in stabilizer}
    assert len(stabilizer) == 16
    assert anticommutes(LOGICAL_X, LOGICAL_Z)
    assert all(not anticommutes(g, h) for g in GENERATORS for h in (LOGICAL_X, LOGICAL_Z))

    # Four syndrome bits and two logical commutation bits label each coset.
    cosets = defaultdict(set)
    for letters in product("IXYZ", repeat=5):
        error = "".join(letters)
        syndrome = tuple(anticommutes(error, g) for g in GENERATORS)
        logical = (anticommutes(error, LOGICAL_Z), anticommutes(error, LOGICAL_X))
        cosets[syndrome, logical].add(error)
    assert len(cosets) == 64
    for group in cosets.values():
        representative = next(iter(group))
        assert group == {multiply(representative, h) for h in stabilizer}

    def counts(group):
        weights = Counter(5 - e.count("I") for e in group)
        return tuple(weights[i] for i in range(6))

    identity = (1, 0, 0, 0, 15, 0)
    nontrivial = (0, 0, 0, 10, 0, 6)
    histogram = Counter(counts(group) for group in cosets.values())
    assert histogram == {identity: 1, nontrivial: 3,
                         (0, 1, 0, 4, 8, 3): 15, (0, 0, 2, 4, 6, 4): 45}
    zero = {label: group for (syn, label), group in cosets.items() if not any(syn)}
    assert zero[0, 0] == stabilizer
    assert Counter(counts(group) for group in zero.values()) == {identity: 1, nontrivial: 3}
    normalizer = set().union(*zero.values())
    assert len(normalizer) == 64 and counts(normalizer) == (1, 0, 0, 30, 15, 18)
    print("1024 phase-free Paulis form 64 stabilizer cosets of size 16.")
    print("Coset multiplicities by counts at weights 0,...,5:")
    for row, number in sorted(histogram.items(), reverse=True):
        print(f"  {number:2} x {row}")
    print("Normalizer counts:", counts(normalizer))

    v = F(4, 9)
    p0, p1 = (1 + 3 * v) / 4, (1 - v) / 4

    def mass(group):
        return sum(n * p0 ** (5 - w) * p1**w for w, n in enumerate(counts(group)))

    assert sum(map(mass, cosets.values())) == 1
    accepted = {label: mass(group) for label, group in zero.items()}
    # Independent arms. On a Bell pair the Pauli labels must match
    # for nonzero overlap with the original Bell state.
    success = sum(accepted.values()) ** 2
    fidelity = sum(p**2 for p in accepted.values()) / success
    assert success == F(12020089, 1224440064)
    assert fidelity == F(698113987, 1298169612) > F(1, 2)
    assert 3 * v**2 <= 1 and 5 * v**2 <= 1
    print("One-arm acceptance:", sum(accepted.values()))
    print("Joint acceptance:", success)
    print("Conditional Bell fidelity:", fidelity)


def excess(base, k, compressed=False):
    """Return integer numerator and denominator of base^k - 1 or u_k - 1."""
    a, b = base.numerator**k, base.denominator**k
    if compressed:
        # base = z, u_k = (2^k z^k - 1)/(2^k - z^k).
        d = 1 << k
        return (d + 1) * (a - b), d * b - a
    return a - b, b


def first_strict(base, equal, compressed=False):
    """First n with (f_m - 1)(f_n - 1) > 3, for m = n or m = 1."""
    one = excess(base, 1, compressed)
    n = 1
    while True:
        a, b = excess(base, n, compressed)
        c, d = (a, b) if equal else one
        if a * c > 3 * b * d:
            return n
        n += 1


def check_compression():
    """Compare the u formula to directly counting accepted twirled Paulis."""
    for delta in DELTAS:
        v = F(1, 3) + delta
        z = (1 + 3 * v) / 2
        for k in range(1, 9):
            d = 1 << k
            p0 = ((1 + 3 * v) / 4) ** k
            p1 = (1 - p0) / (d**2 - 1)
            # Each logical Pauli admits d/2 auxiliary strings of I and Z.
            mass_i = p0 + (d // 2 - 1) * p1
            mass_x = d // 2 * p1
            visibility = (mass_i - mass_x) / (mass_i + 3 * mass_x)
            u = 1 + F(*excess(z, k, compressed=True))
            assert visibility == u / (u + 2)
            assert u >= z**k
            if k == 1:
                assert visibility == v
    print("Compressed visibilities passed for k = 1,...,8 at all three offsets.")


def check_sizes():
    # S is the last n with universal separability certified by s.
    # Z and U are the first n certified by the simple and exact constructions.
    expected = [(6, 21, 21), (20, 85, 62), (22, 68, 68),
                (94, 357, 283), (67, 202, 202), (354, 1283, 1063)]
    print(" delta     m     S     Z     U")
    for i, (delta, equal) in enumerate(product(DELTAS, (True, False))):
        v = F(1, 3) + delta
        s, z = 2 * v / (1 - v), (1 + 3 * v) / 2
        last_s = first_strict(s, equal) - 1
        first_z = first_strict(z, equal)
        first_u = first_strict(z, equal, compressed=True)
        assert (last_s, first_z, first_u) == expected[i]
        assert last_s < first_u <= first_z
        m = "n" if equal else "1"
        print(f"{str(delta):>6}     {m}  {last_s:4}  {first_z:4}  {first_u:4}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so the checks are enabled.")
    check_active_sets()
    check_qubit_threshold()
    check_five_qubit_code()
    check_compression()
    check_sizes()
