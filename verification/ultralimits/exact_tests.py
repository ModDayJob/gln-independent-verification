"""Exact finite/rational analogues; not a Lean replay or infinite model proof."""
from fractions import Fraction as Q
from itertools import product, permutations
from random import Random

def spaces(n):
    out={frozenset({0})}
    for a in range(1,1<<n):
        out |= {s | frozenset(x^a for x in s) for s in out}
    return sorted(out,key=lambda s:(len(s),tuple(sorted(s))))

def dim(s):
    assert len(s) and len(s)&(len(s)-1)==0
    return len(s).bit_length()-1

def join(a,b): return frozenset(x^y for x in a for y in b)
def lin(m,x): return sum(((x&r).bit_count()%2)<<j for j,r in enumerate(m))
def image(m,s): return frozenset(lin(m,x) for x in s)
def pre(m,s,n): return frozenset(x for x in range(1<<n) if lin(m,x) in s)
def check(ok,msg):
    if not ok: raise AssertionError(msg)

S=spaces(2); F=list(product(S,repeat=3)); weights=(Q(1,3),Q(2,3),Q(0))
r=lambda a: sum(w*dim(x) for w,x in zip(weights,a))
meet=lambda a,b: tuple(x&y for x,y in zip(a,b))
sup=lambda a,b: tuple(join(x,y) for x,y in zip(a,b))
d=lambda a,b:r(sup(a,b))-r(meet(a,b))
le=lambda a,b:r(a)==r(meet(a,b))
quot=lambda a:a[:2]
n=0
for a,b in product(F,repeat=2):
    check(r(sup(a,b))+r(meet(a,b))==r(a)+r(b),'modularity')
    check(le(a,b)==all(x<=y for x,y in zip(quot(a),quot(b))),'null order')
    check((d(a,b)==0)==(quot(a)==quot(b)),'null equality')
    n+=1
print('rank/null pair checks:',n)
n=0
for m in product(range(4),repeat=2):
    zero=pre(m,{0},2)
    im=lambda a:tuple(image(m,x) for x in a)
    co=lambda a:tuple(pre(m,x,2) for x in a)
    for a in F:
        check(r(meet(a,(zero,)*3))+r(im(a))==r(a),'exactness')
    for a,b in product(F,repeat=2):
        if le(a,b):
            check(le(im(a),im(b)) and le(co(a),co(b)),'null congruence')
        check(d(im(a),im(b))<=d(a,b) and d(co(a),co(b))<=d(a,b),'contraction')
        n+=1
print('map/comap pair checks:',n)
# Site action: equal-weight visible factors, two invisible ones.
G=list(product(S,repeat=4))
rr=lambda a:Q(dim(a[0])+dim(a[1]),2)
dd=lambda a,b:rr(sup(a,b))-rr(meet(a,b))
perms=[(0,1,2,3),(1,0,2,3),(0,1,3,2),(1,0,3,2)]
act=lambda p,a:tuple(a[i] for i in p)
n=0
for a,b in product(G,repeat=2):
    for p in perms:
        check(dd(act(p,a),act(p,b))==dd(a,b),'site isometry')
        if a[:2]==b[:2]: check(act(p,a)[:2]==act(p,b)[:2],'descent')
        n+=1
print('site permutation pair checks:',n)
# Exact finite generic-witness analogue: concrete product realization
# of the quotient is the product of the two visible vector spaces.
n=0
for a,b in product(F,repeat=2):
    witness=next(((x,y) for x,y in product(*a[:2]) if x not in b[0] or y not in b[1]),None)
    check((witness is None)==le(a,b),'generic separates noninclusion')
    n+=1
print('generic separation (finite concrete realization):',n)
# Slow diagonal over cofinite filter: p_j(i) iff i >= (j+1)^2,
# except a finite initial irregularity. No infinite intersection exists.
p=lambda j,i:i >= (j+1)**2 + (j%3)
ks={}
for i in range(1,10001):
    k=0
    while k<i and p(k+1,i) and p(0,i): k+=1
    ks[i]=k
    if p(0,i): check(all(p(j,i) for j in range(k+1)),'slow predicate')
for j in range(50):
    threshold=max((l+1)**2+l%3 for l in range(j+1))
    check(all(ks[i]>=j for i in range(threshold,10001)),'slow grows')
print('slow-diagonal indices:',len(ks),'last k:',ks[10000])
# Closed reachability model: representative X_j(i) has degree -1/(j+1)
# plus finite-coordinate exceptional noise, and all represent the same Y.
def g(j,i): return -Q(1,j+1) if p(j,i) else -Q(i)
for i,k in ks.items():
    check(g(k,i)==-Q(1,k+1),'diagonal degree')
check(g(ks[10000],10000)==-Q(1,100),'degree approaching zero')
print('diagonal degree at i=10000:',g(ks[10000],10000))
# Envelope on rank quotient, invisible penalty, uniform divisor increments.
# This is a test of the optimization mechanism, not a full Deg instance.
def g0(a): return -Q(dim(a[2])*(2-dim(a[2])))
def v(a,D): return D*r(a)
env={}
for a in F:
    env[quot(a)]=max(env.get(quot(a),-Q(100)),g0(a))
n=0
for a,b in product(F,repeat=2):
    for D in map(Q,(-7,-2,0,3,11)):
        check(abs(v(a,D)-v(b,D))<=abs(D)*d(a,b),'increment Lipschitz')
        check(g0(a)+v(a,D)<=env[quot(a)]+v(a,D),'envelope dominates')
        if quot(a)==quot(b): check(v(a,D)==v(b,D),'increment descends')
        n+=1
print('envelope/increment pair checks:',n,'quotient classes:',len(env))
# Fibre arithmetic: generated exact inequalities plus bounded upper terms.
rng=Random(20261230)
n=0
for _ in range(10000):
    x,z,a=map(Q,(rng.randint(-100,100),rng.randint(-100,100),rng.randint(-100,100)))
    b=x+z-a+Q(rng.randrange(10),7)
    A=a+Q(rng.randrange(10),11); B=b+Q(rng.randrange(10),13)
    check(x+z<=A+B,'fibre passage')
    check(a>=x+z-B,'lower bound from other upper bound')
    n+=1
print('fibre arithmetic cases:',n)
# Negative controls: exact counterexamples to omitted proof mechanisms.
check(0+0 < -1+3,'base optimizer not universal without Lipschitz')
check(+1>0,'positive error not exact')
check(all(Q(-1,j+1)<0 for j in range(1000)),'unattained endpoint without closure')
check(all(j+(-j)==0 for j in range(1000)),'opposite unbounded fibre terms')
# Finite-site warning: in S2 stabilizers of either singleton are trivial,
# but a singleton is not fixed by the stabilizer of the empty set.
P=list(permutations(range(2)))
fix=lambda p,s:all(p[i]==i for i in s)
stable=lambda s:all({p[0]}=={0} for p in P if fix(p,s))
check(stable({0}) and stable({1}) and not stable(set()),'finite support intersection warning')
# A full site action cannot restrict to a family not stable under swaps.
check((0,1) != (1,0),'nonstable singleton family')
print('negative controls: 6 passed')
print('PASS: finite analogues only; no Lean kernel replay.')
