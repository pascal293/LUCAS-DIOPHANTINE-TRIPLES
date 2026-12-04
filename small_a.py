#!/usr/bin/env python3
"""Fixed-a computer-assisted proof: no Diophantine triple {a,b,c} with values in L_n(s)
for given s and a in [A0,A1] (a<b<c).  Interval arithmetic (mpmath iv).
Usage: python3 small_a.py s A0 A1"""
import sys
from mpmath import mp, iv, mpf, floor
mp.dps = 60; iv.dps = 60
NMAX = 3000   # indices for exact tables / lam table
def setup(s):
    d = iv.sqrt(1+4*iv.mpf(s)); al = (1+d)/2; be = (1-d)/2
    la = iv.log(al); rho = abs(be)/al
    L = [2,1]
    for n in range(2,NMAX+1): L.append(L[-1]+s*L[-2])
    M = [v-1 for v in L]
    lam = [None]*(NMAX+1)
    for n in range(1,NMAX+1):
        e = rho**n + al**(-n)
        lam[n] = mpf('inf') if e.b >= 1 else (-iv.log(1-e)).b   # upper bound
    return al, la, L, M, set(L[2:]), lam
def dist(target, la):
    """lower bound of min_{w>=0} |target - w*la|  (target interval, >=0)"""
    t = target/la; m0 = int(floor(t.mid))
    best = None
    for m in (m0-1, m0, m0+1, m0+2):
        if m < 0: continue
        dd = abs(target - m*la).a
        best = dd if best is None else min(best, dd)
    return best
def dist1(target, la):
    """same but w>=1"""
    t = target/la; m0 = int(floor(t.mid)); best=None
    for m in (m0-1, m0, m0+1, m0+2):
        if m < 1: continue
        dd = abs(target - m*la).a
        best = dd if best is None else min(best, dd)
    return best
def first_index(thr, k, lam, start=1):
    for n in range(start, NMAX+1):
        if k*lam[n] < thr: return n
    return None
def prove(a, T, xmax_a1=None):
    al, la, L, M, Lset, lam = T
    found = []
    if a >= 2:
        D = dist(iv.log(iv.mpf(a)**2), la)
        X0 = first_index(D, 3, lam)
        if X0 is None: return None, None, 'FAIL-X0'
        xs = range(2, X0)
    else:
        X0 = xmax_a1; xs = range(2, X0)
    Ymax = 0
    for x in xs:
        if M[x] % a: continue
        b = M[x]//a
        if b <= a: continue
        if a == 1 and False: pass
        Dab = dist1(iv.log(iv.mpf(b)/a), la)
        if Dab is None or Dab == 0: return X0, Ymax, 'FAIL-D'
        Y0 = first_index(Dab, 2, lam, start=x+1)
        if Y0 is None or Y0+x > NMAX: return X0, Ymax, 'FAIL-Y0'
        Ymax = max(Ymax, Y0)
        for y in range(x+1, Y0):
            if M[y] % a: continue
            c = M[y]//a
            if c <= b: continue
            if bc_in := (b*c+1) in Lset:
                found.append((a,b,c,x,y))
    return X0, Ymax, found
if __name__ == '__main__':
    s, A0, A1 = map(int, sys.argv[1:4])
    T = setup(s)
    maxX = maxY = 0; bad = []; allfound = []
    for a in range(A0, A1+1):
        X0, Y, f = prove(a, T)
        if isinstance(f, str): bad.append((a,f)); continue
        maxX = max(maxX, X0); maxY = max(maxY, Y); allfound += f
    print(f"s={s} a in [{A0},{A1}]: max X0={maxX}, max Y0={maxY}, failures={bad[:5]} ({len(bad)}), triples found={allfound}")
