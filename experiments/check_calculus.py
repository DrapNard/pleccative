"""Exact regression checks for the metric calculus draft; no float arithmetic."""
from fractions import Fraction as Q
from itertools import product

P, N, T = 'P', 'N', 'T'
S = P, N, T
O = ('0', Q(0))
M = dict(zip(product(S, repeat=2), (P, N, P, N, P, T, P, T, N)))

def pt(s, r):
    assert r >= 0
    return (s, Q(r)) if r else O

def d(x, y):
    s, a = x; t, b = y
    return abs(a-b) if s == t else a+b

def add(x, y):
    s, a = x; t, b = y
    if s == t: return pt(s, a+b)
    return pt(s, a-b) if a >= b else pt(t, b-a)

def mul(x, y):
    s, a = x; t, b = y
    return pt(M[s,t], a*b) if a*b else O

def mean(data):
    W = sum(w for x,w in data)
    masses = {s: sum(w*x[1] for x,w in data if x[0] == s) for s in S}
    total = sum(masses.values())
    slopes = {s: 2*(total-2*masses[s]) for s in S}
    for s in S:
        if slopes[s] < 0: return pt(s, Q(-slopes[s], 2*W)), slopes
    return O, slopes

def cost(z, data): return sum(w*d(z,x)**2 for x,w in data)

def gamma(t, right=1): return pt(P,-t) if t < 0 else pt(T,right*t)

X = [O]+[pt(s,a) for s in S for a in range(1,5)]
checks = 0
for x,y,z in product(X,repeat=3):
    assert d(x,y) <= d(x,z)+d(z,y)
    assert (d(x,y)==0) == (x==y)
    assert d(add(x,z),add(y,z)) <= d(x,y)
    assert d(mul(x,z),mul(y,z)) <= z[1]*d(x,y)
    if z[0] in (N,T): assert d(mul(x,z),mul(y,z)) == z[1]*d(x,y)
    checks += 1
print('Metric / separate Lipschitz triples:', checks)
checks=0
for x,y,u,v in product(X,repeat=4):
    assert d(add(x,y),add(u,v)) <= d(x,u)+d(y,v)
    assert d(mul(x,y),mul(u,v)) <= y[1]*d(x,u)+u[1]*d(y,v)
    checks+=1
print('Joint stability quadruples:',checks)
for x in X:
    square=mul(x,x)
    assert square == (O if x==O else pt(N if x[0]==T else P,x[1]**2))
print('Square map checks:',len(X))
H=[Q(i,8) for i in range(-16,17)]
for a,b in product(H,repeat=2): assert d(gamma(a),gamma(b))==abs(a-b)
for h in [Q(1,2**k) for k in range(1,12)]:
    assert d(gamma(-h,2),O)/h==1
    assert d(gamma(h,2),O)/h==2
    assert d(mul(gamma(h),gamma(h)),O)/h==h
    def f(t): return add(pt(P,1+t),pt(N,1+abs(t)))
    # The example in the specification uses N(1-t) on t<0, N(1+t) on t>=0.
    assert d(f(-h),O)/h==2 and d(f(h),O)==0
print('Geodesic pairs:',len(H)**2,'; exact one-sided speed scales: 11')
# Compare predicted optimum against all discrete candidates; verify exact branch quadratic.
G=[O]+[pt(s,Q(i,6)) for s in S for i in range(1,25)]
count=0
for data0 in product(X,repeat=3):
    data=list(zip(data0,(1,2,3)))
    optimum, slopes=mean(data); C=cost(O,data); W=6
    for z in G:
        assert cost(optimum,data)<=cost(z,data)
        if z!=O: assert cost(z,data)==C+W*z[1]**2+slopes[z[0]]*z[1]
    assert sum(v<0 for v in slopes.values())<=1
    count+=1
print('Weighted data sets:',count,'; grid objective comparisons:',count*len(G))
for data in [[(pt(P,6),1),(pt(N,3),1),(pt(T,2),1)],[(pt(s,1),1) for s in S]]:
    print('Example optimum and slopes:',mean(data))
