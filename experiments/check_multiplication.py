"""Exhaustive sign-table search and bounded exact arithmetic checks."""
from itertools import product
from collections import Counter, deque

P, N, T, Z = 'P', 'N', 'T', '0'
S = (P, N, T)

def table(pt, nt, tt):
    return {(a,b): c for a,b,c in ((P,P,P),(P,N,N),(N,P,N),(N,N,P),
        (P,T,pt),(T,P,pt),(N,T,nt),(T,N,nt),(T,T,tt))}

def mulsign(m,a,b):
    return Z if Z in (a,b) else m[a,b]

def assoc_fail(m):
    return sum(mulsign(m,mulsign(m,a,b),c) != mulsign(m,a,mulsign(m,b,c))
               for a,b,c in product(S,repeat=3))

def row(m,s): return tuple(m[s,t] for t in S)

def unit(m): return all(m[P,s]==s for s in S)

def reversible_rows(m): return [s for s in S if set(row(m,s))==set(S)]

def point(s,a): return (s,a) if a and s != Z else (Z,0)

def add(x,y):
    s,a=x; t,b=y
    if not a: return y
    if not b: return x
    if s==t: return point(s,a+b)
    return point(s,a-b) if a>=b else point(t,b-a)

def mul(m,x,y):
    s,a=x;t,b=y
    return point(mulsign(m,s,t),a*b)

m=table(P,T,N)
print('User table (P,N,T):', [row(m,s) for s in S])
print('Nonassociative ordered nonzero sign triples:',assoc_fail(m),'of 27')
print('Reversible / distributive rows:',reversible_rows(m))
for opts in (S,S+(Z,)):
    tables=[(v,table(*v)) for v in product(opts,repeat=3)]
    ass=[v for v,f in tables if not assoc_fail(f)]
    both=[v for v,f in tables if not assoc_fail(f) and unit(f)]
    div=[v for v,f in tables if len(reversible_rows(f))==3]
    print(f'{len(tables)} commutative tables; associative={ass}; associative+unit={both}; full division={div}')

X=[(Z,0)]+[(s,a) for s in S for a in range(1,5)]
count=Counter()
for x,y,z in product(X,repeat=3):
    count['triples']+=1
    count['assoc_fail']+=mul(m,mul(m,x,y),z)!=mul(m,x,mul(m,y,z))
    fails=mul(m,x,add(y,z))!=add(mul(m,x,y),mul(m,x,z))
    count['dist_fail']+=fails
    if fails: count['dist_fail_'+x[0]]+=1
    assert mul(m,x,y)==mul(m,y,x)
    if x[0] in (N,T,Z): assert not fails
    assert mul(m,x,(Z,0))==(Z,0)
print('Bounded exact integer checks:',dict(count))

# Composition of left multiplication maps on unit signs, not the product of factors.
identity=S
maps={s:row(m,s) for s in S}
def compose(f,g): return tuple(f[S.index(a)] for a in g)
seen={identity:()}; q=deque([identity])
while q:
    f=q.popleft()
    for s,g in maps.items():
        h=compose(g,f)
        if h not in seen:
            seen[h]=seen[f]+(s,); q.append(h)
assert len(seen)==27
print('Distinct sequential sign transformations:',len(seen),'of 27; rank counts:',dict(sorted(Counter(len(set(f)) for f in seen).items())))
print('Longest shortest word:',max(map(len,seen.values())))
for f,word in sorted(seen.items()):
    assert tuple(f)==f
    print(''.join(f), '<-', ''.join(word) or '(identity)')

# Every parenthesization of n copies of T, via dynamic programming.
powers={1:{T}}
for k in range(2,13):
    powers[k]={m[a,b] for i in range(1,k) for a in powers[i] for b in powers[k-i]}
print('Possible parenthesized T powers:', {k:sorted(v) for k,v in powers.items()})
assert powers[4]=={P,N}
