"""Exact experiments for provisional exponent relations and multivariable graphs."""
from itertools import product, permutations
from fractions import Fraction
import sympy as sp
from check_equations import P,N,T,Z,S,M,zero,add,mul,pow_left,point

sigma={P:P,N:T,T:N}

def radial_inverse(x):
    s,r=x
    if s==Z: raise ValueError('zero has no radial reciprocal')
    return s,1/sp.sympify(r)

def power(x,n):
    if n==0:
        if x==zero: raise ValueError('0^0 undefined')
        return P,sp.S.One
    return pow_left(radial_inverse(x) if n<0 else x,abs(n))

def twist(x):
    return x if x==zero else (sigma[x[0]],x[1])

def roots(y,n,twisted=False):
    if n==0: raise ValueError('zero index has no root operation')
    if twisted: y=twist(y)
    if y==zero: return {zero} if n>0 else set()
    t,r=y
    a=sp.Pow(r,sp.Rational(1,n))
    return {(s,a) for s in S if power((s,sp.S.One),n)[0]==t}

def rational_power(x,p,q,twisted=False):
    f=Fraction(p,q); p,q=f.numerator,f.denominator
    out=roots(power(x,p),q)
    return {twist(y) for y in out} if twisted else out

# Symbolic graph of each arithmetic expression for fixed input rays.
# Each piece: output ray, polynomial radius, exact Boolean domain.
def pieces(e,env):
    if isinstance(e,str): return [(env[e][0],env[e][1],sp.true)]
    if e[0] not in ('+','*'):
        t,b=point(*e); return [(t,b,sp.true)]
    out=[]
    for (s,a,A),(t,b,B) in product(pieces(e[1],env),pieces(e[2],env)):
        D=sp.And(A,B)
        if e[0]=='*': out.append((Z,0,D) if Z in (s,t) else (M[s,t],a*b,D))
        elif s==Z: out.append((t,b,D))
        elif t==Z: out.append((s,a,D))
        elif s==t: out.append((s,a+b,D))
        else:
            out.extend([(s,a-b,sp.And(D,a>b)),(t,b-a,sp.And(D,b>a)),(Z,0,sp.And(D,sp.Eq(a,b)))])
    return out

def eq_formula(lhs,rhs,env):
    return sp.Or(*(sp.And(A,B,sp.Eq(a,b)) for (s,a,A),(t,b,B) in product(pieces(lhs,env),pieces(rhs,env)) if s==t))

def system_graph(eqs,names):
    radii=sp.symbols(' '.join(names),real=True,seq=True)
    result={}
    for rays in product((Z,*S),repeat=len(names)):
        env={name:(s,r if s!=Z else sp.S.Zero) for name,s,r in zip(names,rays,radii)}
        dom=[sp.Eq(r,0) if s==Z else r>0 for s,r in zip(rays,radii)]
        result[rays]=sp.And(*dom,*(eq_formula(l,r,env) for l,r in eqs))
    return radii,result

def ev(e,env):
    if isinstance(e,str): return env[e]
    if e[0] in ('+','*'): return (add if e[0]=='+' else mul)(ev(e[1],env),ev(e[2],env))
    return point(*e)

if __name__=='__main__':
    vals=[zero]+[(s,sp.Rational(a)) for s,a in product(S,range(1,5))]
    checks=0
    for x,n,tw in product(vals,[*range(-8,0),*range(1,9)],[False,True]):
        if x==zero and n<0: continue
        y=power(x,n); y=twist(y) if tw else y
        rr=roots(y,n,tw)
        assert x in rr
        assert all((twist(power(z,n)) if tw else power(z,n))==y for z in rr)
        checks+=1
    print(f'{checks} exact inverse-relation round-trip cases passed')
    assert rational_power((P,4),1,2)=={(P,2),(N,2)}
    assert rational_power((N,4),1,2)=={(T,2)}
    assert rational_power((T,4),1,2)==set()
    assert rational_power((N,4),1,2)==rational_power((N,4),2,4)
    assert roots((T,9),2,True)=={(T,3)}
    assert roots((N,9),2,True)==set()
    # Compare every permutation: only two preserve P; identity and proposed twist.
    fixed=[p for p in permutations(S) if p[0]==P]
    assert len(fixed)==2 and all(sigma[sigma[s]]==s for s in S)
    print('6 sign permutations; 2 fix P; 1 nontrivial P-fixing involution')
    x,y,z='x','y','z'
    systems=[((('+',x,y),zero),(('*',x,y),(P,4))),
             ((('+',x,y),(P,2)),(('*',x,y),(T,3))),
             ((('*',(P,1),x),x),(('+',x,y),zero)),
             ((('+',('+',x,y),z),zero),(('*',x,y),z))]
    count=0
    for eqs in systems:
        names=('x','y','z') if eqs==systems[-1] else ('x','y')
        rr,graph=system_graph(eqs,names)
        for pts in product(vals,repeat=len(names)):
            env=dict(zip(names,pts)); ss=tuple(s for s,a in pts)
            actual=all(ev(l,env)==ev(r,env) for l,r in eqs)
            predicted=bool(graph[ss].subs(dict(zip(rr,[a for s,a in pts]))))
            assert actual==predicted,(eqs,pts,graph[ss])
            count+=1
    print(f'{count} exact system-graph membership comparisons passed across {len(systems)} systems')
    r,g=system_graph(systems[0],('x','y'))
    print('Nonfalse ray cases for x+y=0 and x*y=P(4):')
    for ss,f in g.items():
        if f!=sp.false: print(ss,f)
    print('No general CAD solver implemented; graph construction only.')
