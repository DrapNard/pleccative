"""Exact finite sign classification and rational-index regression checks."""
from fractions import Fraction
from itertools import product
import sympy as sp
from check_equations import P,N,T,S,zero
from check_extensions import power, roots, rational_power
from check_exponent_rotations import CYCLE, transform

# Left-fold sign power: odd -> identity, even -> P,P,N.
def signs(s,p,q):
    f=Fraction(p,q); p,q=f.numerator,f.denominator
    if p==0: return {P}
    target=s if p%2 else (N if s==T else P)
    if q%2: return {target}
    return {P,N} if target==P else {T} if target==N else set()

def twisted(x,p,q):
    return {transform(y,CYCLE) for y in rational_power(x,p,q)}

checks=0
for s,p,q in product(S,range(-12,13),range(1,13)):
    # Unit radius isolates the sign law, including negative and reduced indices.
    x=(s,sp.S.One); a=Fraction(p,q); p0,q0=a.numerator,a.denominator
    out=rational_power(x,p,q)
    assert {y[0] for y in out}==signs(s,p,q)
    assert out==rational_power(x,3*p,3*q)
    if p0:
        assert out=={power(y,p0) for y in roots(x,q0)}
        if p0>0:
            assert twisted(x,p,q)=={(CYCLE[t],sp.S.One) for t in signs(s,p,q)}
    checks+=1
print(f'{checks} exact sign/parity, reduction and root-first checks passed (positive T indices checked).')
count=0
for s,r,(p,q) in product(S,[sp.Rational(1,16),sp.Integer(16),sp.Integer(81)],[(1,2),(2,3),(3,4),(-1,2),(1,3),(-2,3)]):
    x=(s,r); a=Fraction(p,q)
    out=rational_power(x,p,q)
    assert all(sp.simplify(y[1]-r**sp.Rational(p,q))==0 for y in out)
    assert out=={power(y,a.numerator) for y in roots(x,a.denominator)}
    assert all(power(y,q)==power(x,p) for y in out)
    count+=1
print(f'{count} exact magnitude and equation checks passed.')
assert rational_power((T,sp.Integer(16)),1,2)==set()
assert rational_power((T,sp.Integer(16)),2,2)=={(T,sp.Integer(16))}
assert roots(power((T,sp.Integer(16)),2),2)=={(T,sp.Integer(16))}
assert roots(power((P,sp.Integer(16)),2),2)=={(P,sp.Integer(16)),(N,sp.Integer(16))}
# Composition of two half-powers is not identity; and twist inverse differs from reciprocal index.
assert {z for y in rational_power((P,sp.Integer(16)),1,2) for z in rational_power(y,1,2)}=={(P,sp.Integer(2)),(N,sp.Integer(2)),(T,sp.Integer(2))}
assert twisted((P,sp.Integer(4)),1,2)=={(N,sp.Integer(2)),(T,sp.Integer(2))}
assert twisted((N,sp.Integer(2)),2,1)=={(N,sp.Integer(4))}
print('Counterexamples to unreduced representation, ordinary composition and naive T reciprocal inversion verified.')
