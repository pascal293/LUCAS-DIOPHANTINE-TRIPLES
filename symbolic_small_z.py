import sys
from sympy import symbols, Poly, gcd, cancel, resultant, ZZ, QQ, div
from math import isqrt
s=symbols('s')
def Ls(n):
    L=[2,1+0*s]
    L=[Poly(2,s,domain=ZZ),Poly(1,s,domain=ZZ)]
    for k in range(2,n+1): L.append(L[-1]+Poly(s,s,domain=ZZ)*L[-2])
    return L
def num_L(sv,n):
    L=[2,1]
    for k in range(2,n+1): L.append(L[-1]+sv*L[-2])
    return L
Z=int(sys.argv[1])
L=Ls(Z); M=[l-Poly(1,s,domain=ZZ) for l in L]
const=[]; report={}; MAXB=0
for z in range(4,Z+1):
    for y in range(3,z):
        for x in range(2,y):
            N=M[x]*M[y]; D=M[z]
            g=N.gcd(D)
            N1=N.quo(g) if N.rem(g).is_zero else None
            N1=N.exquo(g); D1=D.exquo(g)
            if D1.degree()<=0:
                const.append((x,y,z,D1.as_expr(),N1.as_expr())); continue
            R=abs(resultant(N1.as_expr(),D1.as_expr(),s))
            if R==0: print('R=0',x,y,z); continue
            # rigorous: Cauchy bound for roots of D1-R and D1+R ; beyond it |D1(s)|>R
            Bd=0
            for sign in (-1,1):
                P=Poly(D1.as_expr()+sign*R,s)
                co=P.all_coeffs(); lead=abs(co[0])
                Bd=max(Bd,1+max(abs(c) for c in co[1:])//lead+1 if len(co)>1 else 0)
            cand=[v for v in range(3,int(Bd)+1) if abs(int(D1.eval(v)))<=R]
            MAXB=max(MAXB,int(Bd))
            for sv in cand:
                Lv=num_L(sv,z); Mv=[t-1 for t in Lv]
                q,r=divmod(Mv[x]*Mv[y],Mv[z])
                if r: continue
                a=isqrt(q)
                if a*a!=q: continue
                if Mv[x]%a or Mv[y]%a: continue
                b,c=Mv[x]//a,Mv[y]//a
                if 1<=a<b<c: report.setdefault(z,[]).append((sv,a,b,c,x,y,z))
print('Z=',Z,'triples found:',report)
print('max Cauchy bound scanned:',MAXB)
print('pairs with D1 constant:',len(const))
for t in const[:20]: print(t)
