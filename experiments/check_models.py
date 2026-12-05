"""Bounded exact-integer regression checks; not substitutes for real proofs."""
from itertools import product, permutations

ZERO = (0, 0)
P, N, T = 1, 2, 3

def point(s, a):
    assert a >= 0
    return (s, a) if a else ZERO

def add(x, y):
    s, a = x
    t, b = y
    if not a: return y
    if not b: return x
    if s == t: return point(s, a+b)
    return point(s, a-b) if a >= b else point(t, b-a)

def scale(k, x):
    return point(x[0], k*x[1])

def distance(x, y):
    return abs(x[1]-y[1]) if x[0] == y[0] else x[1]+y[1]

def real(r):
    return point(P if r >= 0 else N, abs(r))

def aggregate(xs):
    masses = [0]*4
    for s, a in xs: masses[s] += a
    total = sum(masses)
    return next((point(s, 2*masses[s]-total) for s in (P,N,T) if 2*masses[s]>total), ZERO)

def vadd(x, y): return (x[0]+y[0], x[1]+y[1])
def vmul(x, y, q):
    a,b=x; c,d=y
    return (a*c+q*b*d, a*d+b*c)

X = [ZERO] + [point(s, a) for s in (P,N,T) for a in range(1,5)]
p,n,t = [point(s,1) for s in (P,N,T)]
for x in X:
    assert add(x,ZERO)==add(ZERO,x)==x
    if x != ZERO:
        assert len([y for y in X if add(x,y)==ZERO])==2
for x,y in product(X, repeat=2):
    assert add(x,y)==add(y,x)
    assert add(x,y)[1] <= x[1]+y[1]
    for k in range(4): assert scale(k,add(x,y))==add(scale(k,x),scale(k,y))
for a,b in product(range(-4,5),repeat=2): assert add(real(a),real(b))==real(a+b)
nonassoc=0
for x,y,z in product(X,repeat=3):
    assert distance(x,z)<=distance(x,y)+distance(y,z)
    nonassoc += add(add(x,y),z)!=add(x,add(y,z))
    assert len({aggregate(order) for order in permutations((x,y,z))})==1
assert add(add(p,n),t)==t and add(p,add(n,t))==p
assert aggregate((p,n,t))==ZERO
assert aggregate((p,n))==add(p,n)
assert nonassoc>0
print(f'Tripod: {len(X)**3} ordered triples, {nonassoc} nonassociative triples; all assertions passed.')
V=list(product(range(-2,3),repeat=2))
for q in (-1,0,1):
    for x,y,z in product(V,repeat=3):
        assert vadd(vadd(x,y),z)==vadd(x,vadd(y,z))
        assert vmul(vmul(x,y,q),z,q)==vmul(x,vmul(y,z,q),q)
        assert vmul(x,vadd(y,z),q)==vadd(vmul(x,y,q),vmul(x,z,q))
        assert vmul(vadd(y,z),x,q)==vadd(vmul(y,x,q),vmul(z,x,q))
    print(f'Independent coefficients q={q}: {len(V)**3} ordered triples; all assertions passed.')
