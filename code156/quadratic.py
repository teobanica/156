"""Exact translation correlations in odd prime and binary orders."""
from itertools import combinations
from collections import Counter

for p in (3,5,7,11,13,17,19):
    fs=[[s*x*x%p for x in range(p)] for s in range(p)]
    sizes=Counter(zip(*fs)).values()
    assert sorted(sizes)==[1]+[2]*((p-1)//2)
    for a,b in combinations(fs,2):
        f=[(v-u)%p for u,v in zip(a,b)]
        for y in range(1,p):
            assert sorted((f[(x+y)%p]-f[x])%p for x in range(p))==list(range(p))
        # Unnormalized quadratic Fourier sum at zero, squared.
        sign=1 if p%4==1 else -1
        counts=Counter((x+y)%p for x in f for y in f)
        counts[0]-=sign*p
        assert len({counts[k] for k in range(p)})==1
    print('N=%d: quadratic correlations, multiplicities and Gauss phases passed'%p)

for n,pol in enumerate((0b11,0b111,0b1011,0b10011,0b100101),1):
    q=2**n
    def prod(x,y):
        z=0
        while y:
            if y&1:
                z^=x
            y>>=1
            x<<=1
            if x&q:
                x^=pol
        return z
    assert all(len({prod(s,x) for x in range(q)})==q for s in range(1,q))
    fs=[]
    for s in range(q):
        m=[[prod(s,prod(1<<i,1<<j))&1 for j in range(n)] for i in range(n)]
        fs.append([sum(m[i][j] for i in range(n) for j in range(n)
                       if (x>>i)&1 and (x>>j)&1)%4 for x in range(q)])
    assert len(set(zip(*fs)))==q
    for a,b in combinations(fs,2):
        f=[(v-u)%4 for u,v in zip(a,b)]
        for y in range(1,q):
            counts=Counter((f[x^y]-f[x])%4 for x in range(q))
            assert counts[0]==counts[2] and counts[1]==counts[3]
        for y in range(q):
            counts=Counter((f[x]+2*((x&y).bit_count()))%4 for x in range(q))
            u,v=counts[0]-counts[2],counts[1]-counts[3]
            assert u*u+v*v==q
            assert u*v==0 if n%2==0 else abs(u)==abs(v)
    print('N=%d: binary correlations, multiplicities and eighth roots passed'%q)
