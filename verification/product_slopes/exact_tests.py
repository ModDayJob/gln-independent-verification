"""Exact scalar F2 model, not Lean replay. All subspaces bounded.
Integer divisor weights, degree from filtration intersection ranks.
Exhaust all F2^2 quotient pairs and F2^4 intermediate subspaces.
"""
from itertools import product
from functools import lru_cache
from collections import Counter
from fractions import Fraction as F

C=Counter()
def ck(k,x):
    if not x: raise AssertionError(k)
    C[k]+=1
O=frozenset([0])
def top(n):return frozenset(range(1<<n))
def join(X,Y):return frozenset(x^y for x in X for y in Y)
def span(xs):
    X=O
    for x in xs:X=join(X,frozenset([0,x]))
    return X
@lru_cache(None)
def subs(n):
    seen={O}; q=[O]
    while q:
        X=q.pop()
        for x in top(n)-X:
            Y=join(X,frozenset([0,x]))
            if Y not in seen:seen.add(Y);q.append(Y)
    return sorted(seen,key=lambda X:(len(X),tuple(sorted(X))))
def r(X):return len(X).bit_length()-1
@lru_cache(None)
def dg(D,X):
    if not D:return 0
    return min(D)*r(X)+sum(r(X&span(1<<i for i,d in enumerate(D) if d>=k)) for k in range(min(D)+1,max(D)+1))
def left(Y,i,a):
    return frozenset(sum(((cols[k]>>j)&1)<<(j*a+k) for j in range(i) for k in range(a)) for cols in product(Y,repeat=a))
def right(X,i,a):return frozenset(sum(x<<(j*a) for j,x in enumerate(rows)) for rows in product(X,repeat=i))
def tens(Y,X,i=2,a=2):return left(Y,i,a)&right(X,i,a)
def dist(X,Y):return r(X)+r(Y)-2*r(X&Y)
def val(t,X):
    D,Z,A,w=t
    return dg(D,X)+A*sum(r(X&z) for z in Z)+w*r(X)
def both(u,t,V):
    E,Z,A,w=u;D,W,B,v=t
    return dg(tuple(e+d for e in E for d in D),V)+A*sum(r(V&left(z,len(E),len(D))) for z in Z)+B*sum(r(V&right(z,len(E),len(D))) for z in W)+(w+v)*r(V)
def heavy(D,P,Q,A,w):return (D,(P,Q),A,w-A)
def stable(D,Y):
    return max([F(0)]+[F(dg(D,Z)-dg(D,Y),dist(Y,Z)) for Z in subs(len(D)) if Z!=Y])
def slope(D,P,Q,m=0):
    return max([F(-10)]+[F(dg(D,Z)-dg(D,P)-m,r(Z)-r(P)) for Z in subs(len(D)) if P<Z<=Q])
def hinge(x):return max(x,0)
def cut(t):
    # All slopes of rank changes among candidates are integer or half-integer
    # for these integer-coefficient tilts in dimension 2. Mesh 1/4.
    S=subs(len(t[0]));R=max(abs(x) for x in t[0])+2*t[2]+abs(t[3])+1
    # For nonintegral tilt coefficients a mesh remains a valid cut; no exact
    # slope-resolution assumption is used.
    start=-int(R)-2; end=int(R)+2
    prev=None; out=[]
    for k in range(4*(end-start)+1):
        s=F(start)+F(k,4)
        X=max(S,key=lambda X:(val(t,X)-s*r(X),r(X)))
        if prev is None:ck('cut begins at top',X==top(len(t[0])))
        else:
            ck('cut nested maximizers',X<=prev)
            if X!=prev:
                wt=r(prev)-r(X);mu=F(val(t,prev)-val(t,X),wt)
                ck('cut slope bracket',s-F(1,4)<=mu<=s)
                out.append((wt,mu))
        prev=X
    ck('cut ends at zero',prev==O)
    ck('cut sum weights',sum(w for w,_ in out)==len(t[0]))
    ck('cut sum slopes',sum(w*m for w,m in out)==val(t,top(len(t[0]))))
    return out

S=subs(2); V4=subs(4)
assert len(S)==5 and len(V4)==67
weights=list(product((-2,0,3),repeat=2))
pairs=[(P,Q) for P in S for Q in S if P<=Q]
for Y,X in product(S,repeat=2):
    ck('pure rank multiplicativity',r(tens(Y,X))==r(Y)*r(X))
for E,D in product(weights,repeat=2):
    ED=tuple(e+d for e in E for d in D)
    for Y,X in product(S,repeat=2):
        ck('degree tensor identity',dg(ED,tens(Y,X))==r(X)*dg(E,Y)+r(Y)*dg(D,X))
    for (P,Y),(Q,X) in product(pairs,repeat=2):
        L=join(tens(P,X),tens(Y,Q)); U=tens(Y,X)
        cr=r(P)*r(X)+(r(Y)-r(P))*r(Q)
        cd=dg(ED,tens(P,X))+(r(Y)-r(P))*dg(D,Q)+(dg(E,Y)-dg(E,P))*r(Q)
        ck('corner rank',r(L)==cr)
        ck('corner degree',dg(ED,L)==cd)
        a=slope(D,Q,X);b=slope(E,P,Y)
        for V in V4:
            if not L<=V<=U:continue
            dr=r(V)-cr
            ck('near_tens zero error',dg(ED,V)<=cd+(a+b)*dr)
            for m in (F(1,7),F(2,3)):
                aa=slope(D,Q,X,m);bb=slope(E,P,Y,m)
                ck('subDegree_le_of_near positive error',dg(ED,V)<=cd+(aa+bb)*dr+(6+2*(r(Y)-r(P)))*m)

# Independent envelope test: all mixed subspaces, non-coordinate tilt anchors.
tilts=[(D,(P,Y),A,w) for D in [(-2,3),(3,-2),(0,0)] for P,Y in [(S[1],S[2]),(S[3],S[4]),(O,top(2))] for A,w in [(0,-1),(2,-1),(3,1)]]
for t in tilts:
    c=cut(t)
    for s in range(-8,9):
        ck('cut positive-part majorant',sum(w*hinge(mu-s) for w,mu in c)<=max(val(t,X)-s*r(X) for X in S))
    for u in tilts:
        M=sum(w*max(val(u,Y)+mu*r(Y) for Y in S) for w,mu in c)
        for V in V4:ck('both_le scalar envelope',both(u,t,V)<=M)

# Heavy projection estimate and two-ramp envelope, direct comparison.
for E in weights:
    for P,Y in pairs:
        for m in (F(1,7),F(2,3)):
            R=F(5); w=F(-2); A=stable(E,P)+stable(E,Y)+abs(w)+R
            u=heavy(E,P,Y,A,w)
            for mu in range(-5,6):
                for V in S:
                    Z=join(V&Y,P)
                    ck('heavy projection interval',P<=Z<=Y)
                    ck('heavy projection estimate',val(u,V)+mu*r(V)<=A*r(P)+dg(E,Z)+(w+mu)*r(Z)+m)
            if P==Y:continue
            f=r(Y)-r(P); b=slope(E,P,Y,m); Ap=stable(E,Y)
            B=max(F(0),b+Ap,(b*f+m-(dg(E,Y)-dg(E,P)))/f)+1
            j=(b*f+m-(dg(E,Y)-dg(E,P)))/B
            ck('ramp coefficient signs',0<=j<=f and B>0)
            A=stable(E,P)+Ap+10
            u=heavy(E,P,Y,A,0)
            for mu in range(-10,11):
                H=A*r(P)+dg(E,P)+3*m+r(P)*mu+(f-j)*hinge(mu+b)+j*hinge(mu+b-B)
                for V in S:ck('two ramp upper envelope',val(u,V)+mu*r(V)<=H)
# Check the foundational scalar degree fibre for every 2x2 F2 matrix,
# integral weight pair, and pair of subspaces. No multiplication assumed.
for rows in product(range(4),repeat=2):
    def app(x):return sum(((row&x).bit_count()%2)<<i for i,row in enumerate(rows))
    for E,D in product(weights,repeat=2):
        if any((row>>j)&1 and E[j]>D[i] for i,row in enumerate(rows) for j in range(2)):continue
        for X,Z in product(S,repeat=2):
            L=frozenset(x for x in X if app(x) in Z)
            R=join(frozenset(app(x) for x in X),Z)
            ck('foundational rank fibre',r(X)+r(Z)==r(L)+r(R))
            ck('foundational degree fibre',dg(E,X)+dg(D,Z)<=dg(E,L)+dg(D,R))
# Negative controls: normalized internal F2^2 rank, repeated proper internal
# line is invariant in all sites under trivial action but covariance is nonzero.
M=top(2); I=span([1]); rho=lambda X:F(r(X),r(M))
ck('nonpure rank countermodel',rho(I&I)==F(1,2) and rho(I&I)!=rho(I)*rho(I))
# Removing Near permits rank-one tensor with positive degree but zero proposed slope.
Y=X=top(2);E=D=(1,1)
ck('missing Near counterexample',dg(tuple(e+d for e in E for d in D),tens(Y,X))>0)
for k,v in sorted(C.items()):print(f'{k}: {v:,}')
print(f'TOTAL: {sum(C.values()):,} assertions passed')
print('F2^2 subspaces:',len(S),'F2^4 subspaces:',len(V4),'quotient intervals:',len(pairs))
