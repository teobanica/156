"""Illustration of the labeling test over the field of order 25."""
from itertools import product, combinations

if not __debug__:
    raise SystemExit("Keep assertions enabled")
F = list(product(range(5), repeat=2))
zero, one = F[0], (1, 0)
def add(x,y):
    return ((x[0]+y[0])%5,(x[1]+y[1])%5)
def sub(x,y):
    return ((x[0]-y[0])%5,(x[1]-y[1])%5)
def mul(x,y):
    return ((x[0]*y[0]+2*x[1]*y[1])%5,(x[0]*y[1]+x[1]*y[0])%5)
def tr(x):
    return 2*x[0]%5
inv = {u: next(v for v in F if mul(u,v)==one) for u in F[1:]}
missing = {}
for c in F[1:]:
    gap = set(range(5))-{tr(add(u,mul(c,inv[u]))) for u in F[1:]}
    if gap:
        missing[c]=sorted(gap)
assert missing=={(0,1):[0],(0,4):[0]}
assert not set(missing).intersection({mul(z,z) for z in F})
print('missing',missing)
def edge(x,y):
    return mul(sub(x[0],y[0]),sub(x[1],y[1])) in (one,(4,0))
anchors = [(zero,zero),(one,one)]
candidates=[w for w in product(F,repeat=2) if all(edge(w,b) for b in anchors)]
groups=[t for t in combinations(candidates,3) if all(edge(u,v) for u,v in combinations(t,2))]
assert len(candidates)==5
assert groups==[tuple(((x,0),(x,0)) for x in (2,3,4))]
print('common neighbors',candidates)
print('triangles',groups)
