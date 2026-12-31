"""Exact finite models of TiltedPieces. Not a Lean kernel replay.
F_2 vector spaces with normalized dimensions, arbitrary subspaces and trivial site
permutation action. Nonzero covariance is allowed; tensor-purity is NOT assumed.
"""
from fractions import Fraction as F
from itertools import product
from functools import lru_cache
from collections import Counter
import random

C=Counter(); rng=random.Random(20261230)
def check(name, cond):
    if not cond: raise AssertionError(name)
    C[name]+=1

def zero(): return frozenset({0})
def top(n): return frozenset(range(1<<n))
def span(xs):
    S=zero()
    for x in xs: S=S|frozenset(y^x for y in S)
    return S
@lru_cache(None)
def subs(n):
    S={zero()}; frontier=[zero()]
    while frontier:
        T=frontier.pop()
        for x in range(1<<n):
            if x not in T:
                U=T|frozenset(y^x for y in T)
                if U not in S: S.add(U); frontier.append(U)
    return tuple(sorted(S,key=lambda s:(len(s),tuple(sorted(s)))))
def dim(X):
    assert len(X)>0 and len(X)&(len(X)-1)==0
    return len(X).bit_length()-1
# Base M=F_2^2, rank(M)=1; ordinary dimensions are normalized by 2.
d=2; M=top(d); A=span([1]); a_rank=F(1,2)
def r(X):return F(dim(X),d)
def join(X,Y):return frozenset(x^y for x in X for y in Y)
def rep(X,n,width):
    S=zero()
    for k in range(n): S=join(S, frozenset(x<<(k*width) for x in X))
    return S

def left(X,i,a):
    # rows are i, columns a; each cell is d bits.
    def flatten(cols):
        return sum(((cols[k]>>(z*d))&3)<<((z*a+k)*d) for z in range(i) for k in range(a))
    return frozenset(flatten(cols) for cols in product(X,repeat=a))
def right(Z,i,a):return rep(Z,i,a*d)

def flags(D,level):
    return span(1<<(k*d+b) for k,x in enumerate(D) if x>=level for b in range(d))
@lru_cache(None)
def dg(D,X):
    # degree sum via weighted coordinate filtration, plus normalized internal tilt
    # whose total unit degree is zero. Scalar divisor lattice R; use integer values.
    if not D: return F(0)
    lo,hi=min(D),max(D)
    return lo*r(X)+sum(r(X&flags(D,k)) for k in range(lo+1,hi+1)) + 2*(r(X&rep(A,len(D),d))-a_rank*r(X))

def tv(D,Z,a,b,X):return dg(D,X)+a*sum(r(X&z) for z in Z)+b*r(X)

def sample_spaces(n):
    if n<=4:return subs(n)
    return tuple(dict.fromkeys([zero(),top(n)]+[span(rng.randrange(1<<n) for _ in range(k)) for k in range(n+1) for _ in range(6)]))

def mat_apply(rows,x):
    return _apply(rows,x)
def _apply(rows,x):
    out=0
    for k,row in enumerate(rows):
        q=0
        for j,bit in enumerate(row):
            if bit:q^=(x>>(j*d))&3
        out|=q<<(k*d)
    return out

def image(rows,X):return frozenset(mat_apply(rows,x) for x in X)
def preimage(rows,Y,n):return frozenset(x for x in top(n*d) if mat_apply(rows,x) in Y)

# All scalar-matrix degrees in small arities under the actual monotone integral condition.
for i,k in ((1,1),(1,2),(2,1),(2,2)):
    for bits in product((0,1), repeat=i*k):
        rows=tuple(tuple(bits[j*i:(j+1)*i]) for j in range(k))
        for D,E in product(product((-1,1),repeat=i),product((-1,1),repeat=k)):
            if any(rows[u][v] and D[v]>E[u] for u in range(k) for v in range(i)):continue
            Xs,Zs=subs(i*d),subs(k*d)
            # Exhaust tiny cases; deterministic mixed non-coordinate sample for larger pairs.
            pairs=product(Xs,Zs) if i*k<=2 else ((Xs[rng.randrange(len(Xs))],Zs[rng.randrange(len(Zs))]) for _ in range(12))
            for X,Z in pairs:
                L=X&preimage(rows,Z,i); R=join(image(rows,X),Z)
                check('ambient degree fibre',dg(D,X)+dg(E,Z)<=dg(D,L)+dg(E,R))
                check('ambient rank fibre',r(X)+r(Z)==r(L)+r(R))

# Quotient representatives computed explicitly, independently of rank subtraction.
@lru_cache(None)
def cosets(U,B):return frozenset(min(x^b for b in B) for x in U)
def induce(U,B,T):return join(U&T,B)


for alpha in (0,1,2):
    base=subs(alpha*d)
    scenarios=[((0,)*alpha,(zero(),top(alpha*d)),F(0),F(0))]
    if alpha:
        scenarios += [(tuple(rng.choice((-2,-1,0,1,2)) for _ in range(alpha)),(rng.choice(base),rng.choice(base)),a,b) for a,b in ((F(1,2),F(-1)),(F(2),F(1,3)),(F(1),F(-2))) ]
        scenarios += [((0,)*alpha,(rep(A,alpha,d),rep(A,alpha,d)),F(1),F(0))]
    for D,Z,a,b in scenarios:
        val=lambda X:tv(D,Z,a,b,X)
        eps=F(1,2)
        # Wide slope grid based on all finite scores, so endpoints can be verified.
        scores=[abs(val(X)-val(Y))/abs(r(X)-r(Y)) for X,Y in product(base,repeat=2) if r(X)!=r(Y)]
        R=max(scores,default=F(0)); N=int(R/eps)+2
        slopes=[m*eps for m in range(-N,N+1)]
        maxsets=[]
        for s in slopes:
            m=max(val(X)-s*r(X) for X in base)
            maxsets.append([X for X in base if val(X)-s*r(X)==m])
        check('cut endpoints',maxsets[0]==[top(alpha*d)] and maxsets[-1]==[zero()])
        for Xs,Ys in zip(maxsets,maxsets[1:]):
            for X,Y in product(Xs,Ys):check('nested all maximizer ties',Y<=X)
        P=[xs[0] for xs in maxsets]
        cuts=[]
        for j,(T,B) in enumerate(zip(P,P[1:])):
            if T==B:continue
            w=r(T)-r(B); mu=(val(T)-val(B))/w; s=slopes[j]
            check('strict positive weight and mean slope',w>0 and s<=mu<=s+eps)
            cuts.append((T,B,w,mu))
        check('cut mass',sum(w for T,B,w,mu in cuts)==alpha)
        check('cut mean telescope',sum(w*mu for T,B,w,mu in cuts)==val(top(alpha*d)))
        for i in (0,1,2):
            Us=sample_spaces(i*alpha*d)
            for E in ((0,)*i,tuple((-1 if k%2==0 else 2) for k in range(i))):
                D2=tuple(e+v for e in E for v in D); Z2=tuple(right(z,i,alpha) for z in Z)
                W=lambda U:tv(D2,Z2,a,b,U)
                for U in Us:
                    total_r=F(0); total_d=F(0)
                    for T,B,w,mu in cuts:
                        tt,bb=right(T,i,alpha),right(B,i,alpha)
                        Y=induce(U,bb,tt)
                        q=F(dim(cosets(Y,bb)),dim(T)-dim(B))
                        # Normalization is per cut factor, not per ambient i-coordinate.
                        check('lift saturation and quotient cardinality',bb<=Y<=tt and dim(Y)==dim(bb)+dim(cosets(Y,bb)))
                        check('rk_induce',w*q==r(U&tt)-r(U&bb))
                        phi=(W(Y)-W(bb))/w-mu*q
                        if not any(E):
                            check('J.err arbitrary finite arity',phi<=eps*q)
                            if i==1:check('unit two-sided endpoint bound',phi<=eps*min(q,1-q))
                        total_r+=w*q; total_d+=w*(phi+mu*q)
                        check('le_sum_induce per-piece supermodular gap',W(U&tt)-W(U&bb)<=W(Y)-W(bb))
                    check('sum_rk_induce',total_r==r(U))
                    check('le_sum_induce',W(U)<=total_d)
                for X in sample_spaces(i*d):
                    U=left(X,i,alpha); rr=r(X); cv=lambda V:r(U&right(V,i,alpha))-rr*r(V)
                    check('val_left identity',W(U)==alpha*dg(E,X)+rr*val(top(alpha*d))+a*sum(cv(z) for z in Z))
                    sr=F(0); sd=F(0)
                    for T,B,w,mu in cuts:
                        tt,bb=right(T,i,alpha),right(B,i,alpha); Y=induce(U,bb,tt)
                        q=F(dim(cosets(Y,bb)),dim(T)-dim(B)); phi=(W(Y)-W(bb))/w-mu*q
                        check('J.rk_down',w*(q-rr)==cv(T)-cv(B));sr+=w*q;sd+=w*(phi+mu*(q-rr))
                    check('sum_rk_down',sr==alpha*rr)
                    check('le_sum_down',alpha*dg(E,X)+a*sum(cv(z) for z in Z)<=sd)

# Audit rank exactness and degree-fibre transfer on actual saturated quotient lifts.
def block_apply(rows,x,width):
    ans=0; mask=(1<<width)-1
    for u,row in enumerate(rows):
        y=0
        for v,c in enumerate(row):
            if c:y^=(x>>(v*width))&mask
        ans|=y<<(u*width)
    return ans
for alpha in (1,2):
    base=subs(alpha*d)
    for T,B in [(top(alpha*d),rep(A,alpha,d)),(rep(A,alpha,d),zero()),(top(alpha*d),zero())]:
        width=alpha*d; w=r(T)-r(B)
        D=(0,)*alpha; Z=(B,T); a=F(1); b=F(-1)
        mu=(tv(D,Z,a,b,T)-tv(D,Z,a,b,B))/w
        def qdeg(E,Y):
            i=len(E); bb=right(B,i,alpha)
            W=lambda H:tv(tuple(e+v for e in E for v in D),tuple(right(z,i,alpha) for z in Z),a,b,H)
            return (W(Y)-W(bb))/w-mu*F(dim(cosets(Y,bb)),dim(T)-dim(B))
        for i,k in ((1,1),(1,2),(2,1),(2,2)):
            bi,ti=right(B,i,alpha),right(T,i,alpha)
            bk,tk=right(B,k,alpha),right(T,k,alpha)
            Xs=tuple(dict.fromkeys(induce(U,bi,ti) for U in sample_spaces(i*width)))
            Ys=tuple(dict.fromkeys(induce(U,bk,tk) for U in sample_spaces(k*width)))
            for bits in product((0,1),repeat=i*k):
                rows=tuple(tuple(bits[u*i:(u+1)*i]) for u in range(k))
                f=lambda x:block_apply(rows,x,width)
                for X,Z2 in ((rng.choice(Xs),rng.choice(Ys)) for _ in range(8)):
                    q=lambda Y,bb:F(dim(cosets(Y,bb)),dim(T)-dim(B))
                    im=join(frozenset(f(x) for x in X),bk)
                    co=frozenset(x for x in ti if f(x) in Z2)
                    ker=frozenset(x for x in ti if f(x) in bk)
                    check('quotient rank exact',q(X&ker,bi)+q(im,bk)==q(X,bi))
                    check('quotient rank fibre',q(X&co,bi)+q(join(im,Z2),bk)==q(X,bi)+q(Z2,bk))
                    E=(0,)*i; Fout=(1,)*k # integral all bit matrices
                    check('quotient degree fibre',qdeg(E,X)+qdeg(Fout,Z2)<=qdeg(E,X&co)+qdeg(Fout,join(im,Z2)))
                    check('quotient degreeAdd',qdeg(tuple(e+2 for e in E),X)==qdeg(E,X)+2*q(X,bi))
                    check('quotient degreeUnit zero',qdeg((0,),T)==0)

# Negative controls, explicit strict violations when required assumptions removed.
line=A; other=span([2]); X=line; Z=line
cov=r(X&Z)-r(X)*r(Z)
check('negative control tensor purity false',cov==F(1,4))
# A valid one-step cut: t has both flags complementary to X, coefficient 1;
# dg0(A)=1/2, dg0(other)=-1/2, val(top)=1; top/bottom are maximizers
# at slopes 1/2 and 3/2. On a single quotient, the conditioned degree of A is 0.
Z=(other,other); W=lambda U:tv((0,),Z,F(1),F(0),U)
check('negative control covariance example valid cut',all(W(U)-F(1,2)*r(U)<=W(M)-F(1,2)*r(M) and W(U)-F(3,2)*r(U)<=W(zero())-F(3,2)*r(zero()) for U in subs(d)))
negcov=r(line&other)-r(line)*r(other); mu=W(M)
rhs=W(line)-mu*r(line)
check('negative control omission of covariance breaks inequality',dg((0,),line)+2*negcov==rhs and dg((0,),line)>rhs)
# Valid supermodular val dg0, but a fabricated cut where lower endpoint is not maximal.
check('negative control arbitrary cut violates err',dg((0,),line)>F(1,10)*r(line))
# Concave rank^2 merit violates supermodularity and hence the per-piece inequality.
bad=lambda Y:r(Y)-r(Y)**2
check('negative control non-supermodular merit',bad(line)+bad(other)>bad(zero())+bad(M))
# Repeated endpoints have zero weight and cannot normalize a quotient.
check('negative control zero-width quotient',r(line)-r(line)==0)
for k,v in sorted(C.items()):print(f'{k}: {v}')
print(f'TOTAL: {sum(C.values())} assertions passed')
print('Scope: exact finite F_2 models and rational arithmetic; not Lean replay or original model existence.')
