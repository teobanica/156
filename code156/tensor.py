"""Exact calculations with the unnormalized 2 by 2 matrix and the tensor generator."""
from fractions import Fraction
from itertools import product


def adjoint(a):
    return [[x.conjugate() for x in row] for row in zip(*a)]


def mul(a, b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]


def scale(c, a):
    return [[c*x for x in row] for row in a]


def eye(n):
    return [[int(i==j) for j in range(n)] for i in range(n)]


def norm2(x):
    return x*x.conjugate()


def tensor(a):
    return [[a[i][k]*a[j][l].conjugate() for k,l in product(range(2),repeat=2)]
            for i,j in product(range(2),repeat=2)]


# Python complex multiplication and addition on these small Gaussian integers are exact.
c=[[1,1],[1j,-1j]]
cc=mul(c,c)
assert mul(c,adjoint(c))==scale(2,eye(2))
assert all(norm2(x)==2 for row in cc for x in row)
assert mul(cc,c)==scale(2+2j,eye(2))
# K has eigenvalues +/-sqrt(3), with projectors (I +/- K/sqrt(3))/2.
k=[[1,1-1j],[1+1j,-1]]
assert mul(k,k)==scale(3,eye(2)) and k==adjoint(k)
for i,j in product(range(2),repeat=2):
    assert 2*c[i][j]==(1-1j)*(i==j)+(1+1j)*k[i][j]
    # Dot product of columns i,j of the matrix of spectral weights.
    assert (1+Fraction(k[0][0]*k[0][0]*(-1)**(i+j),3))/2 == Fraction(1+(i==j),3)
# tr(C)^2=det(C) implies that the ratio of eigenvalues is a primitive cube root.
assert (c[0][0]+c[1][1])**2==c[0][0]*c[1][1]-c[0][1]*c[1][0]!=0
# Column Gram for the eigenvalue columns and their completion (cyclotomic counts).
for a,b in product(range(3),repeat=2):
    counts=[sum((r*(a-b))%3==j for r in range(3)) for j in range(3)]
    assert counts==([3,0,0] if a==b else [1,1,1])
print('N=2: powers, projection weights and completed phase Gram passed')
b=tensor(c)
assert mul(b,b)==scale(2,adjoint(b))
systems=[scale(2,eye(4)),b,adjoint(b)]
v=[[1],[0],[0],[1]]
w=[[1],[0],[0],[-1]]
for i,u in enumerate(systems):
    assert mul(u,v)==scale(2,v)
    for j,t in enumerate(systems):
        x=mul(adjoint(u),t)
        assert mul(u,t)==mul(t,u)
        assert mul(adjoint(mul(u,w)),mul(t,w))==[[8*(i==j)]]
        if i==j:
            assert x==scale(4,eye(4))
        else:
            assert all(norm2(y)==4 for row in x for y in row)
            assert all(x[a][b]==2 for a,b in product((0,3),repeat=2))
            assert sum(x[a][a] for a in range(4))==4
print('N=4: tensor generator, fixed vector, traces and three orthogonal lines passed')
