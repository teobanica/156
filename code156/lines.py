"""Exact two-variable Fourier sums. Reduce integer polynomials modulo Phi_m."""
from itertools import combinations
phi={2:[1,1],3:[1,1,1],4:[1,0,1],5:[1]*5,6:[1,-1,1],7:[1]*7,
     8:[1,0,0,0,1],9:[1,0,0,1,0,0,1],10:[1,-1,1,-1,1],12:[1,0,-1,0,1]}

def zero(p,h):
    n=len(h)-1
    for j in range(len(p)-1,n-1,-1):
        v=p[j]
        for i,c in enumerate(h):
            p[j-n+i]-=v*c
    return not any(p)

for m,h in phi.items():
    k=next(d for d in range(2,m+1) if m%d==0)
    for twist in (0,1):
        for a,b in combinations(range(k),2):
            def z(s,t):
                return twist*(s*t*t+s*s*t)
            for x in range(m):
                for y in range(m):
                    coeff=[0]*m
                    for t in range(m):
                        for u in range(m):
                            p=(b-a)*t*u+z(b,t)-z(a,t)+x*t+y*u
                            coeff[p%m]+=1
                    solutions=[t for t in range(m) if ((b-a)*t+y)%m==0]
                    assert len(solutions)==1
                    t=solutions[0]
                    coeff[(z(b,t)-z(a,t)+x*t)%m]-=m
                    assert zero(coeff,h)
        # Exceeding k with multiplication maps repeats a residue modulo k.
        if k<m:
            assert len({k*t%m for t in range(m)})<m
    print('m=%d, k=%d: all Fourier sums with and without line phases passed'%(m,k))
