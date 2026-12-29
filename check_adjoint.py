"""Exact finite checks for adjoint.tex. Standard Python 3, no packages needed.

Find the matrix algebra by multiplying by the generators on the right.
Tr(AB) on any basis has the same rank as the full group trace table.
The calculations do not verify a uniform theorem over Galois images.
"""
from itertools import product


def identity(n):
    return tuple(tuple(int(i == j) for j in range(n)) for i in range(n))


def flat(A):
    return tuple(x for row in A for x in row)


def mul(A, B, p):
    cols = tuple(zip(*B))
    return tuple(tuple(sum(x * y for x, y in zip(row, col)) % p
                       for col in cols) for row in A)


def blocks(*args):
    n = sum(map(len, args))
    rows = []
    for A in args:
        k = len(rows)
        rows.extend((0,) * k + row + (0,) * (n - k - len(A)) for row in A)
    return tuple(rows)


def insert(basis, vec, p):
    w = [x % p for x in vec]
    for i in range(len(w)):
        x = w[i]
        if not x:
            continue
        if i in basis:
            w = [(u - x * v) % p for u, v in zip(w, basis[i])]
        else:
            inv = pow(x, -1, p)
            basis[i] = tuple(u * inv % p for u in w)
            return True
    return False


def ranks(gens, p):
    queue = [identity(len(gens[0]))]
    basis, words = {}, []
    for mat in queue:
        if insert(basis, flat(mat), p):
            words.append(mat)
            queue.extend(mul(mat, g, p) for g in gens)
    traces = {}
    transposed = [flat(zip(*w)) for w in words]
    for a in map(flat, words):
        insert(traces, [sum(u * v for u, v in zip(a, b)) for b in transposed], p)
    return len(traces), len(words)


def adjoint(A, p):
    """Conjugation on sl2, with coordinates (upper, diagonal, lower)."""
    (a, b), (c, d) = A
    inv_det = pow((a * d - b * c) % p, -1, p)
    B = ((a*a, -2*a*b, -b*b), (-a*c, a*d+b*c, b*d), (-c*c, 2*c*d, d*d))
    return tuple(tuple(x * inv_det % p for x in row) for row in B)


I = identity(2)
X = ((1, 1), (0, 1))
Y = ((1, 0), (1, 1))


def test_group_algebras(p):
    # V = U + U, H acts on the first U. Its centralizer Lie algebra is
    # the sum of two scalar lines and sl2 on the second U.
    def test(pairs, expected):
        h = [adjoint(a, p) for a, b in pairs]
        z = [blocks(I, adjoint(b, p)) for a, b in pairs]
        n = [blocks(u, v) for u, v in zip(h, z)]
        observed = (ranks(h, p), ranks(z, p), ranks(n, p))
        assert observed == expected, (p, pairs, observed)

    test([(X, X), (Y, Y)], ((9, 9), (10, 10), (10, 10)))
    test([(X, I), (Y, I)], ((9, 9), (1, 1), (10, 10)))
    test([(X, I), (Y, I), (I, X), (I, Y)], ((9, 9), (10, 10), (19, 19)))
    # A nontrivial Jordan block of length 3 contributes two radical dimensions.
    test([(X, I), (Y, I), (I, X)], ((9, 9), (1, 3), (10, 12)))

    # Now H = SL2 x SL2 with two geometric ideals and only scalars in z.
    for diag, want in [(True, 9), (False, 18)]:
        pairs = [(X, X), (Y, Y)] if diag else [(X, I), (Y, I), (I, X), (I, Y)]
        n = [blocks(adjoint(a, p), adjoint(b, p), I) for a, b in pairs]
        assert ranks(n, p)[0] - 1 == want

    # Binary tetrahedral group: full adjoint block but trivial plus subgroup.
    j = next(x for x in range(p) if (x*x + 1) % p == 0)
    i2 = pow(2, -1, p)
    q = ((j, 0), (0, -j))
    r = ((0, 1), (-1, 0))
    t = (((1+j)*i2, (1+j)*i2), ((j-1)*i2, (1-j)*i2))
    words = [I]
    seen = {I}
    for a in words:
        for b in (q, r, t):
            m = mul(a, b, p)
            if m not in seen:
                seen.add(m)
                words.append(m)
            assert len(seen) <= 24
    assert len(seen) == 24 and 24 % p
    test([(q, I), (r, I), (t, I)], ((9, 9), (1, 1), (10, 10)))


def check_lifts(p):
    # Exhaust all p^4 lifts of a fixed 2-by-2 unipotent modulo p^2.
    for a, b, c, d in product(range(p), repeat=4):
        M = ((1+p*a, 1+p*b), (p*c, 1+p*d))
        m, u = p, I
        while m:
            if m & 1:
                u = mul(u, M, p*p)
            m //= 2
            M = mul(M, M, p*p)
        assert u == ((1, p), (0, 1))
    return p**4


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    primes = [13, 17, 29, 37, 41]
    for prime in primes:
        test_group_algebras(prime)
    print("7 matrix group tests per prime passed at", primes)
    print("Exhaustive unipotent lifts passed:", sum(check_lifts(p) for p in (5, 7, 11, 13)))
