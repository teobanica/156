"""Check the conditional neighbour bound on all normalized exceptions."""
from pathlib import Path
from collections import Counter

def normalize(a):
    scale=pow(a[1]-a[0],-1,len(a))
    return tuple((x-a[0])*scale%len(a) for x in a)

def relative(a,b):
    return normalize([b[a.index(i)] for i in range(len(a))])

def admissible(a):
    p=len(a)
    return all(1 not in Counter((a[(x+h)%p]-a[x])%p for x in range(p)).values()
               for h in range(1,p))

root=Path(__file__).resolve().parent
cpu=(root/'graph_cpu.txt').read_text().splitlines()
gpu=(root/'graph_scan.txt').read_text().splitlines()
assert gpu[1:]==cpu
vertices={tuple(map(int,l.split())) for l in (root/'other13.txt').read_text().splitlines()}
assert len(vertices)==104
assert all(sorted(a)==list(range(13)) and a==normalize(a) and
           a!=tuple(range(13)) and admissible(a) for a in vertices)
degrees=Counter(sum(a!=b and admissible(relative(a,b)) for b in vertices) for a in vertices)
assert degrees=={0:39,4:65}
print("CPU and CUDA histograms agree. Normalized exceptions:",len(vertices))
print("degree, multiplicity:",sorted(degrees.items()))
