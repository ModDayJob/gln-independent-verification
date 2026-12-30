"""Exhaustive finite relation test of the maximal-level elimination step.
Two F2 components, second invisible (rank weight zero).
No import from the upstream repository, and no proof of infinite Henkin syntax.
"""
from itertools import product

def subspaces():
    s={frozenset({0})}
    for a in (1,2,3):
        s |= {u|frozenset(x^a for x in u) for u in s}
    return sorted(s,key=lambda x:(len(x),sorted(x)))

def first(s): return frozenset(x&1 for x in s)
def second(s): return frozenset(x>>1 for x in s)
def join_relation(p,r):
    return frozenset((a,z,b) for a,z,b in product(range(2),repeat=3)
                     if (a+2*z) in p and (a+2*b) in r)
def projected(j): return frozenset(z for a,z,b in j)
def check(v):
    if not v: raise AssertionError('elimination or witness property')

S=subspaces()
families=list(product(S,repeat=2))
tested=valid=actual_failures=0
for P,R in product(families,repeat=2):
    tested+=1
    p,r=P[0],R[0]
    # Null feasibility: visible first projection of P lies in that of R.
    j=join_relation(p,r)
    if first(p)<=first(r):
        valid+=1
        check(projected(j)==second(p))
        # For every candidate root constraint W, containment after elimination.
        for w in ({0},{0,1}):
            check((projected(j)<=w)==(second(p)<=w))
    elif projected(j)!=second(p):
        actual_failures+=1
check(actual_failures>0)
print('Henkin finite relation pairs:',tested)
print('null-feasible elimination cases:',valid)
print('infeasible pairs with lost root values:',actual_failures)
# Construct a witness for every matrix f: F2^2 -> F2^2 and every X,
# with f(b)=t; no requirement of an arbitrary common preimage outside fX.
def apply(m,x):return sum(((row&x).bit_count()%2)<<j for j,row in enumerate(m))
n=0
for f,X in product(product(range(4),repeat=2),S):
    for t in range(4):
        w=[b for b in X if apply(f,b)==t]
        check(bool(w)==(t in {apply(f,b) for b in X}))
        if w:
            check(w[0] in X and apply(f,w[0])==t)
        n+=1
print('image witness cases:',n)
print('PASS: finite elimination/witness analogues; not symbolic kernel replay.')
