"""Compare the two exponent conventions on exact equation solution sets."""
from itertools import product
import sympy as sp
from check_equations import P,N,T,S,zero,add
from check_exponent_rotations import SWAP,CYCLE,exponent
from check_extensions import power

# Each nonzero input has radius r>0. Both candidate outputs have radius r².
# Equality with x requires r=1; cancellation with x also requires r=1.
# Equality with x² requires only that their output signs agree.
def classify(perm):
    fixed, cancelled, unchanged = set(),set(),set()
    for s in S:
        x=(s,sp.S.One); y=exponent(x,2,perm)
        if y[0]==s: fixed.add(s)
        else: cancelled.add(s)
        if y==power(x,2): unchanged.add(s)
    return fixed,cancelled,unchanged

if __name__=='__main__':
    expected={'swap':({P,T},{N},{P,N}), 'cycle':({N,T},{P},set())}
    checks=0
    for name,perm in [('swap',SWAP),('cycle',CYCLE)]:
        fixed,cancelled,unchanged=classify(perm)
        assert (fixed,cancelled,unchanged)==expected[name]
        print(name, 'F(x)=x:',sorted(fixed),'at r=1; F(x)+x=0:',sorted(cancelled),'at r=1; F(x)=x²:',sorted(unchanged),'at any r>0; all include zero')
        for s,r in product(S,[sp.Rational(1,3),sp.Rational(1,2),sp.S.One,sp.Integer(2),sp.Integer(3),sp.sqrt(2)]):
            x=s,r; y=exponent(x,2,perm)
            assert (y==x)==(s in fixed and r==1)
            assert (add(y,x)==zero)==(s in cancelled and r==1)
            assert (y==power(x,2))==(s in unchanged)
            checks+=3
        y=exponent(zero,2,perm)
        assert y==zero and add(y,zero)==zero and y==power(zero,2)
        checks+=3
    print(f'{checks} exact equation membership regression checks passed.')
