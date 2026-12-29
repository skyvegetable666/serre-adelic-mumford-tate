"""Finite checks for the formulas in specialization.tex, using Python 3.9+.

These check examples only. They do not establish a Galois-image theorem.
"""
from itertools import product


def matrix_check(p):
    # The upper triangular group with diagonal (a,1,a) has an abelian
    # quotient G_m and stable lower central term the Heisenberg group.
    # The diagonal acts trivially on the centre, so a commutator with
    # a translation is needed to reach that direction.
    modulus = p * p
    one = (1, 0, 0, 0, 1, 0, 0, 0, 1)

    def mul(x, y):
        return tuple(
            sum(x[3*i+k] * y[3*k+j] for k in range(3)) % modulus
            for i in range(3) for j in range(3)
        )

    def inverse(x):
        # General invertible upper triangular matrix.
        a, b, c, _, d, e, _, _, f = x
        r, s, t = (pow(v, -1, modulus) for v in (a, d, f))
        ans = (r, -r*b*s, r*(b*s*e-c)*t, 0, s, -s*e*t, 0, 0, t)
        assert mul(x, ans) == mul(ans, x) == one
        return tuple(v % modulus for v in ans)

    def comm(x, y):
        return mul(mul(x, y), mul(inverse(x), inverse(y)))

    def power(x, n):
        z = one
        while n:
            if n & 1:
                z = mul(z, x)
            n //= 2
            x = mul(x, x)
        return z

    d = (2, 0, 0, 0, 1, 0, 0, 0, 2)
    u = (1, 1, 0, 0, 1, 0, 0, 0, 1)
    v = (1, 0, 0, 0, 1, 1, 0, 0, 1)
    # Include lifts with off-diagonal and diagonal perturbations.
    for x in (u, v, mul(u, v)):
        for a, b, c, e in product((0, 1), repeat=4):
            z = mul((1+p*a, p*b, p*c, 0, 1, p*e, 0, 0, 1+p*a), x)
            expected = list(one)
            expected[1] = p * x[1]
            expected[5] = p * x[5]
            expected[2] = p * ((x[2]-x[1]*x[5]*pow(2, -1, p)) % p)
            assert power(z, p) == tuple(expected)

    data = ((d, u, 1, 1), (d, v, 5, pow(4, -1, p)),
            (u, v, 2, -pow(2, -1, p)))
    tables = []
    for outer, inner, pos, slope in data:
        values = [comm(outer, comm(d, power(inner, j))) for j in range(p+1)]
        target = list(one)
        target[pos] = p * (slope % p)
        assert values[p] == tuple(target)
        for j in range(p):
            target[pos] = j*slope
            assert all((x-y) % p == 0 for x, y in zip(target, values[j]))
        tables.append(values[:p])
    residue = set()
    for a, b, c in product(*tables):
        z = mul(mul(a, b), c)
        residue.add((z[1] % p, z[2] % p, z[5] % p))
    assert len(residue) == p**3
    return len(residue)


def tail_check():
    # A finite prefix and an infinitely repeated two-bit period.
    # The period determines the cofinite image. Removing any finite
    # set still leaves both types of coordinates.
    elements = set(range(16))
    subgroups = {frozenset([0])}
    for _ in range(4):
        subgroups |= {
            a.union(x ^ y for x in a) for a in subgroups for y in elements
        }
    assert len(subgroups) == 67  # All subspaces of F_2^4.
    finite_support = {x for x in elements if x >> 2 == 0}

    def period(c):
        return {x >> 2 for x in c}

    def project(c, offset):
        # Four consecutive coordinates beyond the prefix.
        return {
            tuple((x >> (2 + (offset+i) % 2)) & 1 for i in range(4))
            for x in c
        }

    for c in subgroups:
        assert len(c) == len(c & finite_support) * len(period(c))
        for other in subgroups:
            for offset in (0, 1):
                assert (project(c, offset) <= project(other, offset)) == (
                    period(c) <= period(other)
                )
    diagonal = {0, 12}
    assert len(period(diagonal)) == 2 < len(period(elements))
    for i in (0, 1):
        assert {x[i] for x in project(diagonal, 0)} == {0, 1}
    # Single-coordinate kernels need not generate finite support.
    coupled = {0, 3}
    assert coupled <= finite_support
    assert not any(x in coupled for x in (1, 2))
    return len(subgroups)**2


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to run the checks.")
    count = sum(matrix_check(p) for p in (7, 11, 13, 17, 19))
    print("Checked", count, "residual tuples and the first congruence layers.")
    print("Checked", tail_check(), "ordered pairs of binary subgroups.")
