"""Finite checks of examples in graded.tex. No Galois comparison is certified.
Run with python3 -B check_graded.py in this directory.
"""

from itertools import product
from math import gcd
from check_adjoint import I, X, Y, adjoint, blocks, identity, ranks


def conjugation_generators(gens, p):
    # End(F_p^2) = scalars + sl_2 when p is odd.
    return [blocks(identity(1), adjoint(g, p)) for g in gens]


def check_conjugation(p):
    # SL2 vs GL2, and the full diagonal group on the same space.
    units = range(1, p)
    torus = [((x, 0), (0, 1)) for x in units]
    special = conjugation_generators([X, Y], p)
    diagonal = conjugation_generators(torus, p)
    assert ranks(special, p) == (10, 10)
    assert ranks(special + diagonal, p) == (10, 10)
    assert ranks(diagonal, p) == (3, 3)
    # Check directly with trace and determinant, independent of that basis.
    # Each split distinct-root spectrum appears on a diagonal matrix.
    split = {((x+y) % p, x*y % p) for x, y in product(units, repeat=2)}
    all_polys = {(a, b) for a in range(p) for b in units}
    assert len(split) == p * (p-1) // 2
    assert {((t+s) % p, (t*s-u*v) % p)
            for t, u, v, s in product(range(p), repeat=4)
            if (t*s-u*v) % p} == all_polys
    # The equality of spectral closures in the proof is geometric.
    assert split != all_polys
    # For a nonsplit polynomial, Frobenius interchanges its two roots.
    for a, b in all_polys - split:
        # x^p = a-x in F_p[x]/(x^2-ax+b).
        x, y = 1, 0
        for _ in range(p):
            x, y = (-b*y) % p, (x+a*y) % p
        assert (x, y) == (a, p-1)
    return len(all_polys)


def check_rows(p):
    # h is a prescribed vector. The extra projective coordinate enforces
    # a scalar, independently of which basis is used to write the rows.
    n = 0
    for h in product(range(p), repeat=2):
        for u in product(range(p), repeat=2):
            for z in range(p):
                dx, dy = (u[i] - z*h[i] for i in range(2))
                rows_zero = (dx + dy) % p == (dx + 2*dy) % p == 0
                assert rows_zero == (u == tuple(z*a % p for a in h))
                if z == 1:
                    assert rows_zero == (u == h)
                n += 1
    return n


def check_measure():
    # Disconnected example. Each row agrees on half the two-point orbit.
    orbit = [(1, 0), (0, 1)]
    h = (1, 1)
    successes = [{j for j, u in enumerate(orbit) if u[i] == h[i]}
                 for i in (0, 1)]
    assert all(len(s) == 1 for s in successes)
    assert not set.intersection(*successes)
    # In Z_p^* the zero set of x-1 has positive counts at every finite
    # level, although the proportions go to zero. Check the exact counts.
    n = 0
    for p in [2, 3, 5, 7]:
        for a in range(1, 7):
            q = p**a
            units = [u for u in range(q) if gcd(u, q) == 1]
            assert len(units) == q - q // p
            assert sum((u - 1) % q == 0 for u in units) == 1
            n += 1
    return n


if __name__ == "__main__":
    assert I == identity(2)
    print("characteristic polynomials:", sum(check_conjugation(p) for p in [5, 7, 11, 13]))
    print("anchored row evaluations:", sum(check_rows(p) for p in [2, 3, 5, 7, 11]))
    print("finite measure levels:", check_measure())
    print("All finite examples passed.")
