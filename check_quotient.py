"""Finite tests for Lemma 2. Run with Python 3.9+ and no third-party packages.

For an isogeny of unramified tori with lattices D Z^n -> Z^n and
Frobenius W downstairs, compute the image on finite-field points from
the fixed points on (Q/Z)^n, using W' = D^{-1} W D upstairs.
Independently compute A / (ell W - 1) A where A = coker D.
Compare all invariant factors via the element-order distributions.
The test does not check any arithmetic or period comparison hypotheses.
"""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd, prod


def mul(matrix, vec):
    return tuple(sum(a*b for a, b in zip(row, vec)) for row in matrix)


def add(x, y, mod):
    return tuple((a+b) % m for a, b, m in zip(x, y, mod))


def subgroups(gens, mod):
    zero = (0,)*len(mod)
    generated = {zero}
    for g in gens:
        if g in generated:
            continue
        coset_reps = [zero]
        x = g
        while x not in generated:
            coset_reps.append(x)
            x = add(x, g, mod)
        generated = {add(x, y, mod) for x in generated for y in coset_reps}
    return generated


def order_histogram(group, subgroup, mod):
    assert subgroup <= group
    unseen = group.copy()
    counts = Counter()
    while unseen:
        rep = next(iter(unseen))
        unseen.difference_update(add(rep, x, mod) for x in subgroup)
        x = rep
        order = 1
        while x not in subgroup:
            x = add(x, rep, mod)
            order += 1
            assert order <= len(group)
        counts[order] += 1
    assert sum(counts.values()) * len(subgroup) == len(group)
    return counts


def matrix_minus_one(w, ell):
    return tuple(tuple(ell*a - (i == j) for j, a in enumerate(row))
                 for i, row in enumerate(w))


def inverse(matrix):
    n = len(matrix)
    r = [[Fraction(x) for x in row] + [Fraction(i == j) for j in range(n)]
         for i, row in enumerate(matrix)]
    for j in range(n):
        k = next(k for k in range(j, n) if r[k][j])
        r[j], r[k] = r[k], r[j]
        pivot = r[j][j]
        r[j] = [x/pivot for x in r[j]]
        for k in range(n):
            if k != j:
                r[k] = [x-r[k][j]*y for x, y in zip(r[k], r[j])]
    return tuple(tuple(row[n:]) for row in r)


def fixed_points(w, ell):
    # (ell W - 1) x is integral, so the columns of its inverse generate
    # all solutions modulo the integral lattice.
    a = matrix_minus_one(w, ell)
    gens = [tuple(v % 1 for v in col) for col in zip(*inverse(a))]
    points = subgroups(gens, (1,)*len(a))
    assert all(all(t % 1 == 0 for t in mul(a, x)) for x in points)
    return points


def compare(diag, w, ell):
    n = len(diag)
    assert gcd(prod(diag), ell) == 1
    assert all((a*diag[j]) % diag[i] == 0 for i, row in enumerate(w)
               for j, a in enumerate(row))
    upstairs = tuple(tuple(a*diag[j]//diag[i] for j, a in enumerate(row))
                     for i, row in enumerate(w))
    points = fixed_points(w, ell)
    source = fixed_points(upstairs, ell)
    image = {tuple((d*x) % 1 for d, x in zip(diag, v)) for v in source}
    observed = order_histogram(points, image, (1,)*n)
    defect = set(product(*(range(m) for m in diag)))
    relations = {tuple(x % d for x, d in zip(mul(matrix_minus_one(w, ell), v), diag))
                 for v in defect}
    expected = order_histogram(defect, relations, diag)
    assert observed == expected, (diag, w, ell, observed, expected)
    return observed


def main():
    cases = []
    for d in range(1, 13):
        for w in (-1, 1):
            cases.append(((d,), ((w,),)))
    for d in (1, 2, 3, 4, 6):
        for w in (((1, 0), (0, 1)), ((0, 1), (1, 0)),
                  ((0, -1), (1, -1)), ((0, -1), (1, 0)),
                  ((1, -1), (1, 0)), ((1, 2), (0, -1))):
            cases.append(((d, d), w))
    # An involution with different matrices on source and target.
    cases.extend([((4, 2), ((1, 2), (0, -1))),
                  ((6, 3), ((1, 2), (0, -1))),
                  ((2, 4), ((1, 0), (2, -1)))])
    count = 0
    for diag, w in cases:
        for ell in (3, 5, 7, 11, 13, 17):
            if gcd(prod(diag), ell) != 1:
                continue
            observed = compare(diag, w, ell)
            if len(diag) == 1:
                assert sum(observed.values()) == gcd(diag[0], ell*w[0][0]-1)
            count += 1
    for ell in (3, 5, 7):
        rotation = ((0, 1, 0), (0, 0, 1), (1, 0, 0))
        assert compare((2, 2, 2), rotation, ell) == {1: 1, 2: 1}
        count += 1
    assert compare((2, 2), ((1, 0), (0, 1)), 5) == {1: 1, 2: 3}
    assert compare((2, 2), ((0, -1), (1, -1)), 5) == {1: 1}
    print(f"Passed {count} lattice/prime cases and two explicit checks.")


if __name__ == "__main__":
    main()
