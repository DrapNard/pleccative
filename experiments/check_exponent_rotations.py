"""Compare candidate output sign permutations; exact checks, not a general proof."""
from itertools import product, permutations
import sympy as sp
from check_equations import P,N,T,Z,S,M,zero,add,mul
from check_extensions import power, rational_power

IDENTITY=dict(zip(S,S))
SWAP={P:P,N:T,T:N}
CYCLE={P:N,N:T,T:P}
REVERSE={v:k for k,v in CYCLE.items()}

def transform(x,perm):
    return x if x==zero else (perm[x[0]],x[1])

def inv(perm): return {v:k for k,v in perm.items()}

def exponent(x,n,perm): return transform(power(x,n),perm)

def root(y,n,perm):
    if n==0: raise ValueError('zero index')
    if y==zero: return {zero} if n>0 else set()
    s,r=transform(y,inv(perm))
    radius=sp.Pow(r,sp.Rational(1,n))
    return {(t,radius) for t in S if power((t,sp.S.One),n)[0]==s}

def distance(x,y):
    return abs(x[1]-y[1]) if x[0]==y[0] else x[1]+y[1]

def candidate_rational(x,p,q,perm):
    return {transform(y,perm) for y in rational_power(x,p,q)}

if __name__=='__main__':
    vals=[zero]+[(s,sp.Rational(a)) for s,a in product(S,[sp.Rational(1,2),1,2,3,4])]
    for name,perm in [('swap',SWAP),('cycle',CYCLE),('reverse control',REVERSE)]:
        count=0
        for x,n in product(vals,range(-8,9)):
            if n==0 or (x==zero and n<0): continue
            y=exponent(x,n,perm); rr=root(y,n,perm)
            assert x in rr
            assert all(exponent(z,n,perm)==y for z in rr)
            count+=1
        print(f'{name}: {count} exact power/root round trips')
        for x,y in product(vals,repeat=2):
            assert transform(add(x,y),perm)==add(transform(x,perm),transform(y,perm))
            assert distance(transform(x,perm),transform(y,perm))==distance(x,y)
        print(f'  {len(vals)**2} exact addition and metric pair checks')
        print('  square root counts (P,N,T):', [len(root((s,sp.Integer(9)),2,perm)) for s in S])
        print('  cube root signs (P,N,T):', [next(iter(root((s,sp.Integer(27)),3,perm)))[0] for s in S])
        for x,p,q in product(vals[1:],range(-3,4),range(1,5)):
            assert candidate_rational(x,p,q,perm)==candidate_rational(x,2*p,2*q,perm)
        print(f'  {len(vals[1:])*7*4} exact rational-index reduction checks')
        assert all(transform(transform(x,perm),inv(perm))==x for x in vals)
    for x in vals:
        assert transform(x,SWAP)==mul((T,1),x)
        assert transform(x,CYCLE)==mul((N,1),mul((T,1),x))
        assert transform(x,REVERSE)==mul((T,1),mul((N,1),x))
        assert transform(transform(x,SWAP),SWAP)==x
        assert transform(transform(transform(x,CYCLE),CYCLE),CYCLE)==x
    print(f'{len(vals)} exact checks of multiplication-derived actions and their periods')
    automorphisms=[]
    for p in permutations(S):
        perm=dict(zip(S,p))
        if all(perm[M[a,b]]==M[perm[a],perm[b]] for a,b in product(S,repeat=2)): automorphisms.append(p)
    assert automorphisms==[S]
    print('All 6 sign permutations tested: identity alone preserves multiplication.')
    print('All 3 candidates retain the same 0/1/2 root-count distribution, but on different target rays.')
