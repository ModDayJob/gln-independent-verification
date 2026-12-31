"""Independent finite and arithmetic checks; not a GLN model or kernel replay.
No floating point. Tests use scalar rational or finite-group analogues.
"""
from fractions import Fraction as F
from itertools import product, permutations
from collections import Counter
from random import Random
from math import floor
R=Random(20261230); C=Counter()
def ck(name,ok):
    if not ok: raise AssertionError(name)
    C[name]+=1
def rank(rows):
    a=[list(map(F,r)) for r in rows]
    if not a:return 0
    i=0
    for j in range(len(a[0])):
        k=next((k for k in range(i,len(a)) if a[k][j]),None)
        if k is None:continue
        a[i],a[k]=a[k],a[i]; x=a[i][j];a[i]=[v/x for v in a[i]]
        for k in range(i+1,len(a)):
            x=a[k][j];a[k]=[u-x*v for u,v in zip(a[k],a[i])]
        i+=1
        if i==len(a):break
    return i
# Crossing flattenings: (a,b)|(c,d) and (b,c)|(d,a).
def flatten(T,n,order):
    return [[T[tuple(dict(zip(order,(a,b,c,d)))[i] for i in range(4))] for c,d in product(range(n),repeat=2)] for a,b in product(range(n),repeat=2)]
for n in (1,2,3,4):
    X={x:int(x[0]==x[2] and x[1]==x[3]) for x in product(range(n),repeat=4)}
    for o in ((0,1,2,3),(1,2,3,0)):
        ck('crossing adjacent-cut full rank',rank(flatten(X,n,o))==n*n)
# Independently contract Boolean square networks. Cut across bc,da,ac,bd
# or across ab,cd,ac,bd; ordinary rational rank, not approximate span.
for n in (2,3):
    for edges in [(1,1,1,1,1,1),(2,1,2,1,1,1),(1,2,1,2,1,1),(2,2,2,2,1,1),(1,1,1,1,2,2),(2,1,1,2,2,1)]:
        ab,bc,cd,da,ac,bd=edges
        for trial in range(30):
            def rand_table(*sizes):return {x:R.randrange(2) for x in product(*(range(z) for z in sizes))}
            A=rand_table(n,da,ab,ac); B=rand_table(n,ab,bc,bd); D=rand_table(n,cd,da,bd); E=rand_table(n,bc,cd,ac)
            T={(a,b,c,d):sum(A[a,l,i,p]*B[b,i,j,q]*E[c,j,k,p]*D[d,k,l,q] for i,j,k,l,p,q in product(*(range(z) for z in edges))) for a,b,c,d in product(range(n),repeat=4)}
            ck('square ab/cd cut rank',rank(flatten(T,n,(0,1,2,3)))<=bc*da*ac*bd)
            ck('square bc/da cut rank',rank(flatten(T,n,(1,2,3,0)))<=ab*cd*ac*bd)
            ck('square nonnegative integral entries',all(isinstance(v,int) and v>=0 for v in T.values()))
# NearSpan is not simply ordinary span: explicit negative control.
# For F=(M,1), Z=(1,0), approximation coefficient 1/M gives error 1/M.
for M in (2,10,100,1000):
    ck('nearSpan negative control ordinary rank',rank([[M,1],[1,0]])==2 and max(abs(F(1)-F(M,M)),abs(F(0)-F(1,M)))==F(1,M))
# NearSpan small-generator reduction: subtract coefficient floors.
for _ in range(2500):
    gs=[[R.randrange(-10,11) for _ in range(4)] for _ in range(3)]
    cs=[F(R.randrange(-50,51),R.randrange(1,12)) for _ in gs]
    u=[sum(c*g[i] for c,g in zip(cs,gs)) for i in range(4)]
    Z=[floor(x+F(1,2)) for x in u]; eps=max(abs(z-x) for z,x in zip(Z,u))
    Y=[z-sum(floor(c)*g[i] for c,g in zip(cs,gs)) for i,z in enumerate(Z)]
    v=[sum((c-floor(c))*g[i] for c,g in zip(cs,gs)) for i in range(4)]
    m=max(abs(x) for g in gs for x in g)
    ck('small generators preserve error',max(abs(y-x) for y,x in zip(Y,v))==eps)
    ck('small generators bounded',max(map(abs,Y))<=eps+len(gs)*m)
# Dyadic integer recurrence used in Rounds and digit decomposition.
for _ in range(2000):
    T=R.randrange(-100000,100001);L=R.randrange(1,12)
    Y=[T]+[R.randrange(-100,101) for _ in range(L-1)]+[0]
    Z=[Y[j]-2*Y[j+1] for j in range(L)]
    ck('digit telescope',sum(2**j*Z[j] for j in range(L))==T)
    H=[2**(L-j)*T-2**L*Y[j] for j in range(L+1)]
    for j in range(L):
        ck('digit residual identity',2**L*Z[j]==2*H[j+1]-H[j])
# Exact modular agreement: two errors <=1/5 cannot bridge half-integer.
# Check sharp threshold with a counterexample at 1/4.
def agree(a,b,e):
    q=a-b; z=floor(q);return min(q-z,z+1-q)<=e
for u,v in product(range(-100,101),repeat=2):
    a,b=F(u,20),F(v,20)
    ck('diagonal modular contradiction',not (agree(a,b+F(1,2),F(1,5)) and agree(b,a,F(1,5))))
ck('diagonal slack necessary',agree(F(1,4),F(1,2),F(1,4)) and agree(F(0),F(1,4),F(1,4)))
for A,B in product(range(1,11),repeat=2):
    t=A*B
    ck('diagonal size bound',A*B*2**(3*t)<=16**t)
# Cube group identities with actual doubled bitstrings and permutations.
def swap(z,x,y):return ((x&~z)|(y&z),(y&~z)|(x&z))
for n in range(1,5):
    N=1<<n
    for z,w,x,y in product(range(N),repeat=4):
        ck('swap symmetric difference',swap(z,*swap(w,x,y))==swap(z^w,x,y))
    for I in range(N):
        bits=[i for i in range(n) if I>>i&1]
        # Random local gates, keeping all other bits intact.
        for trial in range(5):
            p=list(range(1<<len(bits)));R.shuffle(p)
            def gate(x):
                y=p[sum(((x>>i)&1)<<j for j,i in enumerate(bits))]
                return (x&~I)|sum(((y>>j)&1)<<i for j,i in enumerate(bits))
            ck('local gate bijective',len({gate(x) for x in range(N)})==N)
            for z in range(N):
                if z&I not in (0,I):continue
                for x,y in product(range(N),repeat=2):
                    a,b=swap(z,x,y)
                    ck('gate swap absorption',(gate(a),gate(b))==swap(z,gate(x),gate(y)))
    for sig in permutations(range(n)):
        def g(x):return sum(((x>>sig[i])&1)<<i for i in range(n))
        for z in range(N):
            zz=g(z)
            for x,y in product(range(N),repeat=2):
                a,b=swap(z,x,y)
                ck('coordinate permutation equivariance',(g(a),g(b))==swap(zz,g(x),g(y)))
# Scalar finite Rademacher-law analogue of cube, NOT actual GLN gate action.
for n in range(1,6):
    N=1<<n;D=F(3,2)
    def y(z,x):return sum((1 if z>>i&1 else -1)*(1 if x>>i&1 else -1) for i in range(n))
    for z in range(N):
        vals=[y(z,x) for x in range(N)]
        ck('cube centered norm',sum(vals)==0 and D*F(sum(v*v for v in vals),N)==D*n)
        ck('cube antipodal',all(y(z,x)==-y(z^(N-1),x) for x in range(N)))
        for w in range(N):
            cov=D*F(sum(y(z,x)*y(w,x) for x in range(N)),N)
            sq=D*F(sum((y(z,x)-y(w,x))**2 for x in range(N)),N)
            ck('cube Hamming covariance',cov==D*(n-2*(z^w).bit_count()))
            ck('cube Euclidean distance',sq==4*D*(z^w).bit_count())
    for _ in range(100):
        a=[F(R.randrange(-8,9),R.randrange(1,5)) for _ in range(n)]
        b=[F(R.randrange(-8,9),R.randrange(1,5)) for _ in range(n)]
        q=lambda c,x:2*sum(v*(1 if x>>i&1 else -1) for i,v in enumerate(c))
        ck('axes bilinear extension',D*sum(q(a,x)*q(b,x) for x in range(N))/N==4*D*sum(u*v for u,v in zip(a,b)))
# Positive-area extremality: upper per subset, maximal total and
# complement subadditivity force equality. Exhaust possible rational slack.
for n in range(1,12):
    for k in range(n+1):
        for a,b in product(range(7),repeat=2):
            U=F(k)-F(a,4); V=F(n-k)-F(b,4)
            if U+V>=n:ck('extremal area equality',U==k and V==n-k)
# Volume rescale delta = tau^-2 * Delta, exact triangular model.
# gap(x)=max(H-x,0); integral H^2/2; zoom=a->gap(tau*a)/tau.
for j,H in product(range(10),range(1,10)):
    tau=F(1,2**j);Delta=F(H*H,2)
    delta=F(H,1)/tau*(F(H,1)/tau)/2
    ck('volume integral rescaling',delta==4**j*Delta)
# Exact finite rational piecewise-linear lattice model: coordinate
# thresholds, vl=-sum threshold / d; ex(X,Y)=vl(join)-vl(Y).
for _ in range(4000):
    A=[F(R.randrange(-20,21),4) for _ in range(4)]
    B=[F(R.randrange(-20,21),4) for _ in range(4)]
    M=[(a+b)/2 for a,b in zip(A,B)];d=len(A)
    vl=lambda X:-sum(X)/d
    ex=lambda X,Y:sum(max(y-x,0) for x,y in zip(X,Y))/d
    ck('lattice modular volume',vl(A)+vl(B)==vl(list(map(min,A,B)))+vl(list(map(max,A,B))))
    ck('lattice excess swap',ex(A,B)-ex(B,A)==vl(A)-vl(B))
    # Exact midpoint for opposite coordinate profiles, centered law on M.
    ck('midpoint coordinate opposite',all(m-a==-(m-b) for a,b,m in zip(A,B,M)))
    ck('midpoint square identity',sum((a-b)**2 for a,b in zip(A,B))==2*sum((a-m)**2+(b-m)**2 for a,b,m in zip(A,B,M)))
    e=F(R.randrange(1,10),4)
    # normalized layer rank = volume gain / e, lies in [0,1].
    V=[min(max(a,m),m+e) for a,m in zip(A,M)]
    rr=(vl(V)-vl([m+e for m in M]))/e
    ck('normalized layer rank bounds',0<=rr<=1)
# Fourth-moment shell pointwise bound; tail sets are x>=threshold OR x< -threshold.
# Strict negative cutoff matches the source, boundary covered by earlier shell.
for c in (F(1,3),F(1),F(7,3)):
    for i in range(-100,101):
        x=F(i,7)
        K=floor(abs(x)/c)+2
        major=c**4+sum((c*(k+2))**4 for k in range(K) if x>=c*(k+1) or x< -c*(k+1))
        ck('fourth moment shell pointwise bound',x**4<=major)
# Uniform fourth moments are essential: weak convergence alone loses variance.
for n in range(2,100):
    ck('weak limit moment-loss negative control',F(1,n*n)*n*n==1 and F(1,n*n)*n**4==n*n)
# Finite submodule layer quotient and graph rank. All F2^3 subspaces
# and 3x3 linear maps which preserve a selected layer denominator.
def span(xs):
    S=frozenset([0])
    for x in xs:S=S|frozenset(y^x for y in S)
    return S
spaces={span(xs) for xs in product(range(8),repeat=3)}
def dim(S):return len(S).bit_length()-1
def quotient(U,N):return frozenset(min(x^n for n in N) for x in U)
def join(U,V):return frozenset(x^y for x in U for y in V)
for M,N in product(spaces,repeat=2):
    if not N<=M:continue
    mids=[U for U in spaces if N<=U<=M]
    for U in mids:
        ck('layer quotient rank',dim(quotient(U,N))==dim(U)-dim(N))
        for V in mids:
            ck('layer quotient meet',quotient(U&V,N)==quotient(U,N)&quotient(V,N))
            ck('layer quotient join',quotient(join(U,V),N)==join(quotient(U,N),quotient(V,N)))
for rows in product(range(8),repeat=3):
    def app(x):return sum(((x&row).bit_count()%2)<<i for i,row in enumerate(rows))
    for U in spaces:
        image=frozenset(map(app,U));ker=frozenset(x for x in U if app(x)==0)
        ck('rank-nullity finite graph',dim(U)==dim(image)+dim(ker))
        G=frozenset(x|(app(x)<<3) for x in U)
        ck('operator graph rank',dim(G)==dim(U))
# Nonnegative modular prerank quotient: include null coordinates.
for weights in product((0,1,2),repeat=4):
    def rk(S):return sum(weights[i] for i in range(4) if S>>i&1)
    support=sum((w>0)<<i for i,w in enumerate(weights))
    for A,B in product(range(16),repeat=2):
        ck('rank null quotient order', (rk(A|B)<=rk(B)) == ((A&support)&~(B&support)==0))
        ck('rank null quotient modularity',rk(A|B)+rk(A&B)==rk(A)+rk(B))
for k,v in sorted(C.items()):print(f'{k}: {v:,}')
print(f'TOTAL: {sum(C.values()):,} assertions passed')
