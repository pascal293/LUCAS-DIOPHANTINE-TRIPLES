#!/usr/bin/env python3
"""
Diophantine triples with values in the generalized Lucas
sequences L_n(s):  L_0 = 2, L_1 = 1, L_{n+2} = L_{n+1} + s L_n.

A triple is {a,b,c}, 1 <= a < b < c, with
    ab+1 = L_x,  ac+1 = L_y,  bc+1 = L_z,  2 <= x < y < z.
Exact integer arithmetic only (no floating point).

Usage:
  python3 lucas_triples_search.py brute N S_MAX
  python3 lucas_triples_search.py prim N S_MIN S_MAX
"""
import sys
from math import gcd, isqrt


def lucas(s, n_max):
    L = [2, 1]
    for n in range(2, n_max + 1):
        L.append(L[-1] + s * L[-2])
    return L


def triples_with_top_index(M, L, zs):
    """All triples whose largest index z belongs to zs."""
    found = []
    for z in zs:
        for y in range(3, z):
            for x in range(2, y):
                num = M[x] * M[y]
                if num % M[z]:
                    continue
                q = num // M[z]          # must equal a^2
                a = isqrt(q)
                if a * a != q:
                    continue
                if M[x] % a or M[y] % a:
                    continue
                b, c = M[x] // a, M[y] // a
                if not (1 <= a < b < c):
                    continue
                # independent check of the three equations
                assert a * b + 1 == L[x]
                assert a * c + 1 == L[y]
                assert b * c + 1 == L[z]
                found.append((a, b, c, x, y, z))
    return found


def exceptional(M, n_max):
    """Indices n >= 4 such that every prime factor of M[n] divides
    M[m] for some 2 <= m < n (no primitive prime divisor)."""
    P, E = 1, []
    for n in range(2, n_max + 1):
        R = M[n]
        g = gcd(R, P)
        while g > 1:
            R //= g
            g = gcd(R, P)
        if R == 1 and n >= 4:
            E.append(n)
        P *= M[n]
    return E


def is_pow2(v):
    return v > 0 and v & (v - 1) == 0


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "brute":
        n_max, s_max = int(sys.argv[2]), int(sys.argv[3])
        for s in range(1, s_max + 1):
            L = lucas(s, n_max)
            M = [v - 1 for v in L]
            t = triples_with_top_index(M, L, range(4, n_max + 1))
            if s == 2:
                bad = [u for u in t
                       if not all(is_pow2(v) for v in u[:3])]
                print("s=2:", len(t), "triples;",
                      "not all powers of two:", len(bad))
            elif t:
                print("s=%d:" % s, t)
        print("done: 1<=s<=%d, z<=%d" % (s_max, n_max))
    else:
        n_max = int(sys.argv[2])
        s_min, s_max = int(sys.argv[3]), int(sys.argv[4])
        top = (0, 0)
        for s in range(s_min, s_max + 1):
            L = lucas(s, n_max)
            M = [v - 1 for v in L]
            E = exceptional(M, n_max)
            t = triples_with_top_index(M, L, E)
            if t:
                print("s=%d:" % s, t)
            if E and max(E) > top[0]:
                top = (max(E), s)
        print("done: %d<=s<=%d, z<=%d" % (s_min, s_max, n_max))
        print("largest exceptional index: %d (s=%d)" % top)
