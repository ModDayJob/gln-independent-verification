"""Finite rational checks of conditioning inequalities; not a Lean replay."""
from itertools import product
from fractions import Fraction as F

counts = {}
def check(k, condition):
    if not condition:
        raise AssertionError(k)
    counts[k] = counts.get(k, 0) + 1

# All (including non-coordinate) subspaces and linear endomorphisms of F_2^2.
V = frozenset(range(4))
subs = [frozenset(x for x in V if mask >> x & 1) for mask in range(16)]
subs = [s for s in subs if 0 in s and all(x ^ y in s for x in s for y in s)]
assert len(subs) == 5
rk = lambda s: len(s).bit_length() - 1
for col1, col2 in product(V, repeat=2):
    f = lambda x: (col1 if x & 1 else 0) ^ (col2 if x & 2 else 0)
    for X, Z in product(subs, repeat=2):
        left = X & frozenset(x for x in V if f(x) in Z)
        right = frozenset(f(x) ^ z for x in X for z in Z)
        check('rank fibre all maps', rk(left)+rk(right)==rk(X)+rk(Z))
        for A, B in product(subs, repeat=2):
            if all(f(a) in B for a in A):
                check('tilt fibre all admissible flags', rk(X&A)+rk(Z&B)<=rk(left&A)+rk(right&B))
# Without A <= f^-1(B), inequality can fail.
X, Z, A, B = V, frozenset({0}), V, frozenset({0})
check('tilt fibre negative control', rk(X&A)+rk(Z&B)>rk(Z&A)+rk(X&B)) # identity map

# Summation by parts over cut flags, including repeated covariance values.
for interiors in product(range(-3,1), repeat=3):
    C = (0,*interiors,0)
    for h in (F(1,3),F(1),F(2)):
        for s in (-2,0,2):
            lhs=sum((s+j*h)*(C[j]-C[j+1]) for j in range(4))
            check('cut Abel sign and identity',lhs==h*sum(interiors) and lhs<=0)
# Completion of squares for upper bound on conditioned score loss.
for b,d,m in product((F(1,4),F(1),F(3)),range(-5,6),range(-5,6)):
    check('square completion',b*d*d-m*d>=-F(m*m,1)/(4*b))
# Young bound: (mu-s)delta <= beta*delta^2/2 + eta when (mu-s)^2 <= beta*eta.
for b,delta,e,eta in product((F(1,4),F(1),F(3)),range(-5,6),(F(0),F(1,4),F(1),F(2)),(F(1,4),F(1),F(4),F(16))):
    if e*e<=b*eta:
        check('Young bound',e*delta<=b*delta*delta/2+eta)
# Step recovery: weighted covariance total variation bounded by weighted square moment.
for w1,w2,d1,d2,eta in product((F(1,2),F(1),F(2)),(F(1,2),F(1),F(2)),range(-3,4),range(-3,4),(F(1,4),F(1),F(3))):
    m=w1+w2; moment=w1*d1*d1+w2*d2*d2
    variation=w1*abs(d1)+w2*abs(d2)
    check('weighted variation bound',eta*variation<=eta*eta*m+moment)
# Weighted excess/deficit inequality for almost-maximal scores.
for w1,w2,x1,x2,d in product((F(0),F(1,2),F(1),F(3)),(F(0),F(1,2),F(1),F(3)),range(-3,4),range(-3,4),(-3,-2,-1)):
    bad=sum(w for w,x in ((w1,x1),(w2,x2)) if x<d)
    excess=sum(w*max(x,0) for w,x in ((w1,x1),(w2,x2)))
    score=w1*x1+w2*x2
    check('likely_ge quantitative bound',(-d)*bad<=excess-score)
# Positive escaping tail violates uniform bound and defeats the implication.
for n in (2,10,100,1000):
    w=F(1,n); mean=(1-w)*(-1)+w*n
    check('unbounded tail negative control',mean==w and 1-w>=F(1,2))
for k,v in sorted(counts.items()): print(f'{k}: {v}')
print(f'TOTAL: {sum(counts.values())} assertions passed')
print('Scope: exact rational and finite F_2^2 identities, not general model existence or Lean replay.')
