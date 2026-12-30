"""Exact local-basis support tests for consecutive powers. Standard library only."""
from itertools import product

def field(p,poly):
    # Coefficients of a monic modulus in increasing order, omitting the leading 1.
    r=len(poly)
    values=list(product(range(p),repeat=r))
    zero=values[0]
    one=(1,)+(0,)*(r-1)
    def add(x,y):
        return tuple((u+v)%p for u,v in zip(x,y))
    def mul(x,y):
        z=[0]*(2*r-1)
        for i,u in enumerate(x):
            for j,v in enumerate(y):
                z[i+j]+=u*v
        for i in reversed(range(r,len(z))):
            for j,w in enumerate(poly):
                z[i-r+j]-=z[i]*w
        return tuple(v%p for v in z[:r])
    for x in values[1:]:
        assert len({mul(x,y) for y in values})==len(values)
    return values,zero,one,add,mul

def verify(p,poly):
    F,Z,I,add,mul=field(p,poly)
    m=len(F)
    for c,d in product(F[1:],F):
        def step(x,y):
            return mul(c,y),add(x,mul(d,y))
        # This map is multiplication by a generator when its orbit covers
        # all nonzero points. Certify the orbit and every block incidence.
        a=(I,Z)
        orbit=[]
        for j in range(m*m-1):
            orbit.append(a)
            a=step(*a)
            if a==(I,Z):
                break
        if len(orbit)==m*m-1 and a==(I,Z):
            break
    else:
        raise AssertionError("generator not found")
    assert len(set(orbit))==m*m-1 and (Z,Z) not in orbit
    assert step(Z,Z)==(Z,Z)
    base=list(product(F,repeat=2))
    image=base
    for j in range(1,m+1):
        image=[step(x,y) for x,y in image]
        assert len({(a[0],b[0]) for a,b in zip(base,image)})==m*m
    assert step(Z,I)[0]!=Z
    print("side",m,"c",c,"d",d,"order",m*m-1,"system",m+1)

for data in [(3,(0,)),(5,(0,)),(7,(0,)),(3,(1,0)),(11,(0,)),
             (13,(0,)),(5,(2,0)),(3,(1,2,0))]:
    verify(*data)
