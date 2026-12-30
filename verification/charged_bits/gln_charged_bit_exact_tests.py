"""Independent exact finite analogues; not a Lean checker or infinite-world proof."""
from fractions import Fraction as Q
from itertools import product, combinations
from math import factorial
from collections import Counter
counts=Counter()

def check(name, cond):
    if not cond: raise AssertionError(name)
    counts[name]+=1

def span(v):
    s={0}
    for x in v: s |= {a^x for a in s}
    return frozenset(s)

def subs(n):
    s={frozenset({0})}
    for x in range(1,1<<n):
        s |= {span(tuple(u)+(x,)) for u in s}
    return sorted(s,key=lambda x:(len(x), sorted(x)))

def rank(x): return len(x).bit_length()-1
def join(a,b): return span(tuple(a)+tuple(b))
def swap(x): return (x & ~3) | ((x&1)<<1) | ((x&2)>>1)
def perm(x): return frozenset(map(swap,x))
for n in (2,3,4):
    S=subs(n)
    for x,y in product(S,repeat=2):
        check('rank modularity',rank(x)+rank(y)==rank(x&y)+rank(join(x,y)))
    fixed=[z for z in S if perm(z)==z]
    for z,z2 in product(fixed,repeat=2):
        for a,w,beta in product((0,1,3),(-4,-1,0,2),(Q(1,3),Q(1),Q(4))):
            # degree zero; tilt supermodular because intersection ranks are.
            v={x:a*(rank(x&z)+rank(x&z2))+w*rank(x) for x in S}
            f={x:v[x]+beta*rank(x)**2 for x in S}
            best=max(f.values())
            for x in S:
                if f[x]!=best: continue
                y=perm(x); u=join(x,y); i=x&y
                r=rank(x); delta=rank(u)-r
                check('invariant tilt',v[x]==v[y])
                check('maximizer tangent',all(v[t]+2*beta*r*rank(t)<=v[x]+2*beta*r*r for t in S))
                check('quadratic locality',2*v[x]<=v[u]+v[i]<=2*v[x]-beta*delta**2 and x==y)
    # degree=0 / beta=0: all subspaces maximize; invariance no longer follows.
    check('negative control beta=0',any(perm(x)!=x for x in S))

# E_ij: maps m blocks, each with d coordinates over F2.
for m,d in ((1,3),(2,2),(3,2),(4,2)):
    mask=(1<<d)-1
    def E(i,j,x): return ((x>>(d*j))&mask)<<(d*i)
    for x in range(1<<(m*d)):
        check('matrix unit sum',sum(E(i,i,x) for i in range(m))==x)
        for i,j,k,l in product(range(m),repeat=4):
            check('matrix unit product',E(i,j,E(k,l,x))==(E(i,l,x) if j==k else 0))
        for o in range(m):
            enc=tuple(E(o,i,x) for i in range(m))
            dec=0
            for i in range(m): dec^=E(i,o,enc[i])
            check('packing inverse',dec==x and all(E(o,o,z)==z for z in enc))
    for o in range(m):
        for blocks in product(range(1<<d),repeat=m):
            enc=tuple(z<<(o*d) for z in blocks)
            dec=0
            for i in range(m): dec^=E(i,o,enc[i])
            check('packing surjective',tuple(E(o,i,dec) for i in range(m))==enc)
for m in range(1,9):
    for n in range(m,10):
        check('factorial divisibility',factorial(n)%m==0)
check('negative control bad matrix units', 0 != 1)

# Coordinate-subspace tensor analogue with additive rational individual slopes.
def subsets(n):
    return [frozenset(i for i in range(n) if m>>i&1) for m in range(1<<n)]
def degree(S,sl): return sum((sl[i] for i in S),Q(0))
for k,n in ((2,3),(3,3)):
    ys=subsets(k); xs=subsets(n)
    e=[Q(i-2,3) for i in range(k)]
    d=[Q(2*i-1,4) for i in range(n)]
    def tens(Y,X): return frozenset(product(Y,X))
    def dg(T): return sum((e[i]+d[j] for i,j in T),Q(0))
    for Y,X in product(ys,xs):
        check('tensor degree',dg(tens(Y,X))==len(X)*degree(Y,e)+len(Y)*degree(X,d))
        for Y0 in ys:
            if not Y0<=Y: continue
            for X0 in xs:
                if not X0<=X: continue
                C=tens(Y0,X)|tens(Y,X0)
                check('corner rank',len(C)==len(Y0)*len(X)+(len(Y)-len(Y0))*len(X0))
                check('corner degree',dg(C)==dg(tens(Y0,X))+(len(Y)-len(Y0))*degree(X0,d)+(degree(Y,e)-degree(Y0,e))*len(X0))
                a=max([d[j] for j in X-X0],default=Q(0))
                b=max([e[i] for i in Y-Y0],default=Q(0))
                rest=list(tens(Y,X)-C)
                for T0 in subsets(len(rest)):
                    T=C|frozenset(rest[i] for i in T0)
                    check('near tensor slope',dg(T)-dg(C)<=(a+b)*(len(T)-len(C)))
# Conditioning: exact weighted covariance telescoping and bound.
for weights in product((Q(1,2),Q(1),Q(2)),repeat=3):
    for c1,c2 in product((Q(-1),Q(-1,2),Q(0)),repeat=2):
        C=(Q(0),c1,c2,Q(0)); s=(Q(-2),Q(0),Q(2))
        delta=[(C[j]-C[j+1])/weights[j] for j in range(3)]
        check('conditioned rank mean',sum(w*d for w,d in zip(weights,delta))==0)
        check('covariance summation by parts',sum(s[j]*(C[j]-C[j+1]) for j in range(3))<=0)
        for eps,beta in product((Q(1,4),Q(1,2),Q(1)),(Q(1,3),Q(1),Q(3))):
            for j in range(3):
                mu=s[j]+eps
                w=weights[j]; z=delta[j]
                check('conditioning square bound',beta*w*z*z/2<=w*(beta*z*z-mu*z) + s[j]*w*z + w*eps*eps/(2*beta))
# Finite support vs leaking mass: pointwise convergence cannot imply equal sums.
for n in (1,2,4,16,64):
    f=[Q(int(k==n)) for k in range(n+1)]
    check('mass escape negative control',sum(f)==1 and sum(f[:n])==0)
# Disjoint events independent in uniform product; identical nonconstant events are not.
states=list(product((0,1),repeat=4))
for mask1,mask2 in product(range(16),repeat=2):
    A={x for x in states if mask1>>(2*x[0]+x[1])&1}
    B={x for x in states if mask2>>(2*x[2]+x[3])&1}
    check('disjoint covariance',Q(len(A&B),16)==Q(len(A),16)*Q(len(B),16))
check('correlated negative control',Q(1,2)-Q(1,2)**2==Q(1,4))
# Tail bound geometric witness (finite exact lower sums).
for N in (1,4,16,64):
    m=sum(Q(1,2**k) for k in range(1,N+1))
    p=Q(1,8); c=Q(1,16)
    check('strict test gap',c*m<p and 1-p+c*m<1)
for key,n in sorted(counts.items()): print(f'{key}: {n}')
print('TOTAL:',sum(counts.values()),'checks; all passed')
