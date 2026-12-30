"""Section 5. Check the example over Z_2 x Z_6 found in Claude's report.

All sums are exact. A pair (a,b) represents a+b*w for w=exp(2*pi*i/6).
Indices 6*a+b label group elements, not residues modulo 12.
"""
from itertools import combinations

rows = [
    [0] * 12,
    list(range(12)),
    [0, 2, 1, 6, 8, 7, 10, 9, 11, 4, 3, 5],
    [0, 3, 8, 10, 1, 9, 2, 6, 5, 7, 11, 4],
    [0, 4, 10, 9, 7, 1, 11, 5, 3, 2, 8, 6],
    [0, 8, 6, 4, 3, 10, 9, 11, 2, 5, 1, 7],
]
G = range(12)
roots = ((1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1))


def char(x, y):
    return (3*(x//6)*(y//6) + (x % 6)*(y % 6)) % 6


def subtract(x, y):
    return (x//6 - y//6) % 2 * 6 + (x-y) % 6


def total(exponents):
    a = b = 0
    for j in exponents:
        u, v = roots[j % 6]
        a += u
        b += v
    return a, b


def check():
    assert all(r[0] == 0 for r in rows)
    # The unit vector constant on line zero in Fourier coordinates is
    # supported at (gamma,0) in physical coordinates, independently of gamma.
    v = [total(char(x, u) for u in G) for gamma in G for x in G]
    assert v.count((12, 0)) == 12 and v.count((0, 0)) == 132
    pairs = count = 0
    for f, g in combinations(rows, 2):
        delta = [subtract(x, y) for x, y in zip(g, f)]
        assert sorted(delta) == list(G)
        pairs += 1
        for gamma in G:
            for x in G:
                a, b = total(char(gamma, t) + char(x, u) + char(delta[t], u)
                             for t in G for u in G)
                # The entry of the relative product is (a+b*w)/144.
                assert a*a + a*b + b*b == 144
                count += 1
    print("order 144, commuting representatives", len(rows), "common support 12")
    print("permutation differences", pairs, "relative Fourier sums", count,
          "entry modulus 1/12")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    check()
