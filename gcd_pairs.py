#!/usr/bin/env python3
"""Pairs (y,z), 3 <= y < z <= Z, with gcd(M_y, M_z)^2 > M_z, where M_n = L_n(s) - 1.
By Lemma (c | gcd(M_y,M_z) and c^2 > M_z), the indices (y,z) of any Diophantine
triple must be among these pairs.  Exact integer arithmetic only.
Usage: python3 gcd_pairs.py s Z"""
import sys
from math import gcd

def pairs(s, Z):
    L = [2, 1]
    for n in range(2, Z + 1):
        L.append(L[-1] + s * L[-2])
    M = [v - 1 for v in L]
    out = []
    for z in range(4, Z + 1):
        for y in range(3, z):
            G = gcd(M[y], M[z])
            if G * G > M[z]:
                out.append((y, z, G))
    return out

if __name__ == "__main__":
    s, Z = int(sys.argv[1]), int(sys.argv[2])
    P = pairs(s, Z)
    print("s=%d, z<=%d: %d pairs" % (s, Z, len(P)))
    for y, z, G in P:
        print("  (y,z)=(%d,%d), gcd=%d" % (y, z, G))
