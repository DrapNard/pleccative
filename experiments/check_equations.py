"""Exact symbolic reference for fully parenthesized + and * equations.
Requires SymPy. No ordinary pleccative subtraction or division is assumed.
"""
from itertools import product
from functools import lru_cache
import sympy as sp

P,N,T,Z = 'P','N','T','0'
S=(P,N,T)
M=dict(zip(product(S,repeat=2),(P,N,P,N,P,T,P,T,N)))
r=sp.Symbol('r',real=True)
R=sp.Interval.open(0,sp.oo)
zero=(Z,sp.S.Zero)

def point(s,a):
    a=sp.sympify(a)
    return (s,a) if a!=0 else zero

def add(x,y):
    s,a=x; t,b=y
    if s==Z: return y
    if t==Z: return x
    if s==t: return (s,a+b)
    if a>=b: return point(s,a-b)
    return point(t,b-a)

def mul(x,y):
    s,a=x; t,b=y
    return zero if Z in (s,t) else (M[s,t],a*b)

def evaluate(e,x):
    if e=='x': return x
    if e[0] in ('+','*'):
        op=add if e[0]=='+' else mul
        return op(evaluate(e[1],x),evaluate(e[2],x))
    return point(*e)

@lru_cache(None)
def signs(s,n):
    if n==1: return frozenset([s])
    return frozenset(M[a,b] for k in range(1,n) for a in signs(s,k) for b in signs(s,n-k))

def pow_left(x,n):
    if n<1: raise ValueError('positive integer exponent required')
    y=x
    for _ in range(n-1): y=mul(y,x)
    return y

@lru_cache(None)
def condition(p,op):
    p=sp.expand(p)
    if op=='=': return sp.solveset(p,r,domain=sp.S.Reals)
    rel=sp.Gt(p,0) if op=='>' else sp.Lt(p,0)
    if rel==sp.true: return sp.S.Reals
    if rel==sp.false: return sp.S.EmptySet
    return sp.solve_univariate_inequality(rel,r,relational=False)

def pieces(e,s):
    """Yield (output sign, radius polynomial, real positive input domain)."""
    if e=='x': return [(s,r,R)]
    if e[0] not in ('+','*'):
        t,b=point(*e); return [(t,b,R)]
    out=[]
    for (u,a,A),(v,b,B) in product(pieces(e[1],s),pieces(e[2],s)):
        D=A.intersect(B)
        if D==sp.S.EmptySet: continue
        if e[0]=='*':
            out.append((Z,sp.S.Zero,D) if Z in (u,v) else (M[u,v],sp.expand(a*b),D))
        elif u==Z: out.append((v,b,D))
        elif v==Z: out.append((u,a,D))
        elif u==v: out.append((u,sp.expand(a+b),D))
        else:
            for w,c,op in ((u,a-b,'>'),(v,b-a,'<'),(Z,sp.S.Zero,'=')):
                E=D.intersect(condition(a-b,op))
                if E!=sp.S.EmptySet: out.append((w,sp.expand(c),E))
    return out

def solve(lhs,rhs):
    """Return (zero_is_solution, sign -> exact set of positive radii)."""
    sol={s:sp.S.EmptySet for s in S}
    for s in S:
        for (u,a,A),(v,b,B) in product(pieces(lhs,s),pieces(rhs,s)):
            if u==v:
                sol[s]=sol[s].union(A.intersect(B).intersect(condition(a-b,'=')))
    return evaluate(lhs,zero)==evaluate(rhs,zero),sol

if __name__=='__main__':
    expected=[{T},{N},{T},{P,N},{P,T},{P,N}]
    assert all(signs(T,n)==v for n,v in enumerate(expected,1))
    assert all(signs(T,n)==set(S) for n in range(7,41))
    print('T power possible signs n=1..12:',[sorted(signs(T,n)) for n in range(1,13)])
    for s,n in product(S,range(1,41)):
        y=pow_left((s,2),n)
        expected_sign=s if n%2 else (N if s==T else P)
        assert y==(expected_sign,2**n)
    print('120 left-power checks passed')
    x='x'; square=('*',x,x); cube=('*',square,x)
    examples=[(square,(P,9)),(square,(N,9)),(square,(T,9)),(cube,(T,27)),
              (('+',square,x),zero),(('+',(P,5),x),(P,2)),
              (('*',(P,2),x),(P,8)),(('*',zero,x),zero),
              (('*',(P,1),x),x),(('+',square,x),(P,2)),
              (('+',square,x),(N,sp.Rational(1,4))),
              (('+',square,x),(P,1))]
    checks=0
    vals=[zero]+[(s,sp.Rational(i,2)) for s in S for i in range(1,17)]
    for lhs,rhs in examples:
        z,sets=solve(lhs,rhs)
        print(lhs,'=',rhs,'=> zero:',z,'radii:',sets)
        for v in vals:
            predicted=z if v[0]==Z else bool(sets[v[0]].contains(v[1]))
            assert predicted==(evaluate(lhs,v)==evaluate(rhs,v)),(lhs,rhs,v,sets)
            checks+=1
        for s in S:
            for e in (lhs,rhs):
                pp=pieces(e,s)
                for v in vals[1:]:
                    if v[0]!=s: continue
                    matches=[(t,sp.simplify(a.subs(r,v[1]))) for t,a,D in pp if D.contains(v[1])]
                    assert matches==[evaluate(e,v)],(e,v,matches)
    print(f'{len(examples)} symbolic equations; {checks} exact rational membership checks passed')
