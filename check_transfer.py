"""Finite diagnostics for transfer.tex. Run with Python 3 and assertions enabled.

All lengths below are ordinary base-p logarithms of cardinalities.
These computations do not construct the scalar cohomology in SAC I or II.
"""
from itertools import permutations, product
from random import Random


def valuation(x, p, a):
    for i in range(a):
        if x % p:
            return i
        x //= p
    return a


def diagonal_valuations(rows, p, a):
    """Smith exponents of nonzero diagonal entries over Z/p^a."""
    m = p**a
    A = [[x % m for x in row] for row in rows]
    out = []
    while A and A[0]:
        v, i, j = min((valuation(x, p, a), i, j)
                      for i, row in enumerate(A) for j, x in enumerate(row))
        if v == a:
            break
        A[0], A[i] = A[i], A[0]
        for row in A:
            row[0], row[j] = row[j], row[0]
        b = p**v
        inv = pow(A[0][0] // b, -1, m)
        t = [x * inv % m for x in A[0]]
        assert t[0] == b and all(x % b == 0 for row in A for x in row)
        A = [[(x - (row[0] // b) * y) % m for x, y in zip(row[1:], t[1:])]
             for row in A[1:]]
        out.append(v)
    return out


def ker_len(rows, p, a):
    return len(rows[0])*a - sum(a-v for v in diagonal_valuations(rows, p, a))


def small_matrices():
    # Check Smith lengths and rank-one factorizations independently by enumeration.
    pairs = list(product(range(4), repeat=2))
    outer = {tuple(i*j % 4 for i in u for j in v) for u in pairs for v in pairs}
    for xs in product(range(4), repeat=4):
        A = (xs[:2], xs[2:])
        count = sum(all(sum(x*y for x, y in zip(row, z)) % 4 == 0 for row in A)
                    for z in pairs)
        assert count == 2**ker_len(A, 2, 2)
        assert (len(diagonal_valuations(A, 2, 2)) <= 1) == (xs in outer)
    # A local obstruction to treating a prime power as a field.
    assert diagonal_valuations([[2, 0], [0, 2]], 2, 2) == [1, 1]


def small_trace_tables():
    # The trace of the augmentation representation on S3.
    s = list(permutations(range(3)))
    A = [[sum(a == b for a, b in zip(g, h))-1 for g in s] for h in s]
    assert diagonal_valuations(A, 3, 1) == [0, 0]
    for a in range(2, 7):
        assert diagonal_valuations(A, 3, a) == [0, 0, 1, 1]


def cost_test(p, a, seed):
    # V is a graph in R^(h+1). Each joint restriction is a split injection
    # of R^h with cokernel R. Coordinate t belongs to one label on each side.
    # A trace coefficient at t factors through the pair of labels over R.
    # The sum equations eliminate y and leave the following map on x.
    rng = Random(seed)
    h, r, d = 11, 2, 1
    m = p**a
    V = [[int(i == j) for j in range(h)] for i in range(h)]
    V.append([rng.randrange(m) for _ in range(h)])
    left = [[rng.randrange(3) for _ in range(h+1)] for _ in range(r)]
    right = [[rng.randrange(3) for _ in range(h+1)] for _ in range(r)]
    u = [[rng.randrange(m) for _ in range(3)] for _ in range(r)]
    v = [[rng.randrange(m) for _ in range(3)] for _ in range(r)]
    rows = []
    for j in range(r):
        for t in range(h):
            rows.append([u[j][right[j][t]] * v[i][left[i][t]] * V[t][s]
                         for i in range(r) for s in range(h)])
    # y_ji is forced by the first h coordinates. Its last coordinate must
    # agree with the contact equation in the graph too.
    for j, i in product(range(r), repeat=2):
        wt = [u[j][right[j][t]] * v[i][left[i][t]] for t in range(h+1)]
        rows.append([int(k == i) * V[-1][s] * (wt[s]-wt[-1])
                     for k in range(r) for s in range(h)])
    assert ker_len(rows, p, a) >= ((r-d)*h - d*r - r*r)*a


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    small_matrices()
    small_trace_tables()
    for p, a in ((2, 1), (2, 4), (3, 2), (5, 3), (7, 2)):
        for seed in range(6):
            cost_test(p, a, seed)
    print("Passed 256 matrices modulo 4, the S3 trace table through 3^6, and 30 kernel bounds.")
