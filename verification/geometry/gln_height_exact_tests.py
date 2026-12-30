#!/usr/bin/env python3
"""Independent exact arithmetic and finite-model tests; not a Lean proof checker.
Run with Python 3. No third-party dependencies.
"""
from fractions import Fraction as Q
from itertools import product, combinations
from math import comb
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def test_import_graph():
    obj = json.loads((ROOT / 'gln_height_import_graph.json').read_text())
    mods = obj['modules']
    def visit(root):
        seen, pending = set(), [root]
        while pending:
            p = pending.pop()
            if p in seen:
                continue
            assert p in mods, p
            seen.add(p)
            for dep in mods[p]['imports']:
                if dep == 'Mathlib':
                    continue
                pending.append(dep.replace('.', '/') + '.lean')
        return seen
    for root in obj['roots']:
        seen = visit(root['root'])
        assert len(seen) == root['files']
        assert sum(mods[p]['line_count'] for p in seen) == root['lines']
    assert len(mods) == obj['scan']['files']
    return len(obj['roots'])


def test_height_exchange():
    # H <= w' R - (w-w0) R', with w0=15a, w'=30a'.
    vals = (Q(1, 3), Q(1), Q(2), Q(5, 2), Q(11))
    scales = (Q(0), Q(1, 4), Q(1, 2), Q(1))
    n = 0
    for a, ap, mu, stretch, rho, rhop in product(vals, vals, (Q(0),)+vals, vals, scales, scales):
        w = 30*a + stretch
        wp = 30*ap
        R = rho*w
        Rp = max(wp-mu, Q(0)) + rhop*(wp-max(wp-mu,Q(0)))
        upper = wp*R - (w-15*a)*Rp
        assert upper <= mu*w + 450*a*ap
        # Small-w branch: bound at W=30a, then height monotonicity.
        small_w = rho*30*a
        upper_small = 15*ap*(rhop*30*a)
        assert upper_small <= 450*a*ap <= mu*small_w + 450*a*ap
        n += 1
    # Sharp for the scalar premises alone; not a realization of the geometric model.
    a=ap=Q(1); w=Q(30); wp=Q(30); mu=Q(0); R=Rp=Q(30)
    assert wp*R-(w-15*a)*Rp == 450
    assert wp*R-(w-15*a)*Rp > 449
    # A missing rank lower bound can invalidate the conclusion.
    assert wp*R-(w-15*a)*0 > 450
    return n, 2


def test_graph_height_scale():
    vals = (Q(1, 3), Q(1), Q(2), Q(5, 2), Q(11))
    n=0
    for h, X, c0, mu, w in product(vals, repeat=5):
        a, ap, mup = c0*h, c0*h*X, h*X*mu
        assert mup*w+450*a*ap == h*X*(mu*w+450*c0*c0*h)
        n += 1
    return n


def test_rank_lattice():
    # Exhaustively enumerate F_2^4 subspaces using generators.
    ambient = 16
    spaces = {frozenset({0})}
    for v in range(1, ambient):
        spaces |= {frozenset(s | {x^v for x in s}) for s in spaces}
    assert len(spaces) == 67
    rk = lambda s: len(s).bit_length()-1
    n=0; disjoint=0
    for u,v in product(spaces, repeat=2):
        join = {a^b for a in u for b in v}
        meet = u & v
        assert rk(join)+rk(meet)==rk(u)+rk(v)
        n += 1
        if meet=={0}:
            # All integer deficit budgets satisfying the Riemann-style rank bounds.
            for ht1 in range(5):
                for ht2 in range(5):
                    # Ambient 4, expected ranks x1+x2=4, with actual ranks lower by <= heights.
                    for x1 in range(5):
                        x2=4-x1
                        if x1-ht1<=rk(u) and x2-ht2<=rk(v):
                            assert 4-rk(join)<=ht1+ht2
                            disjoint += 1
    return n, disjoint


def test_order_statistics():
    # Exact layer-cake identity: sum k smallest entries = integral (k - hits(a))_+ da.
    vals = (Q(0), Q(1,3), Q(1), Q(5,2))
    n=0
    for m in range(1,7):
        for e in product(vals, repeat=m):
            levels = sorted(set((Q(0),)+e))
            for k in range(m+1):
                integ = sum((b-a)*max(k-sum(v<=a for v in e),0) for a,b in zip(levels,levels[1:]))
                assert integ == sum(sorted(e)[:k])
                n += 1
    return n


def test_binomial_deficit():
    # For J ~ Binomial(m,p), E[(k-J)+] differs from (k-mp)+ by <= sqrt(m)/2.
    # Stronger direct Cauchy-Schwarz bound verified without irrational arithmetic.
    n=0
    for m in range(1,41):
        for p in (Q(0), Q(1,10), Q(1,3), Q(1,2), Q(2,3), Q(9,10), Q(1)):
            probs=[comb(m,j)*p**j*(1-p)**(m-j) for j in range(m+1)]
            assert sum(probs)==1
            assert sum(j*v for j,v in enumerate(probs))==m*p
            variance=sum((j-m*p)**2*v for j,v in enumerate(probs))
            assert variance==m*p*(1-p)
            for k in range(m+1):
                deficit=sum(max(k-j,0)*v for j,v in enumerate(probs))
                err=deficit-max(k-m*p,0)
                assert err>=0 and err*err<=variance
                n+=1
    return n


def test_pruning():
    # Verify integer constraints of exists_prunes; r_n is an exact analytic expression n*exp(-n).
    # e^n >= n^3/6 implies 0<=r_n<=6/n^2 for n>0.
    ncases=0
    for n in range(1,101):
        m=4*(n+1)*2**n; d=16*(n+1)
        assert 4*n*2**n<=m
        assert 4*m<=d*2**n
        assert Q(d,m)==Q(4,2**n)
        ncases+=1
    return ncases


def test_box_model():
    # A toy scalar kernel, not the repository's constructed ell.
    # ell(m,a,b)=max(ab-m min(a,b),0) obeys symmetry and 2-homogeneity.
    vals = (Q(0), Q(1,3), Q(1), Q(2), Q(5,2))
    pos = vals[1:]
    ell=lambda m,a,b:max(a*b-m*min(a,b),Q(0))
    n=0; boxes=0
    for m,a,b,h in product(vals,vals,vals,pos):
        q=ell(m,a,b)
        assert 0<=q<=a*b
        assert q==ell(m,b,a)
        assert ell(h*m,h*a,h*b)==h*h*q
        assert q<=b*max(a-m,0)+b*b
        n+=1
    for x,m,a,b,nu in product(pos,vals,vals,vals,pos):
        val=x*ell(m,a/x,b)
        if x<=nu and a<=x*m:
            assert val<=nu*b*b
            boxes+=1
        if nu<=x and b<=m:
            assert val<=a*a/nu
            boxes+=1
    return n,boxes


def test_crossing_scaling():
    vals = (Q(1,3),Q(1),Q(2),Q(5,2),Q(11))
    n=0
    for h,X,mu,D in product(vals,repeat=4):
        s=1/((1+h)*mu)
        H1=s*(mu+D*s)
        H2=s*h*X*(mu+D*s*h)
        rhs=(1+h)*mu**2+D+h*X*((1+h)*mu**2+D*h)
        assert (H1+H2)/(s*s)==rhs
        n+=1
    return n


def main():
    tests=(test_import_graph,test_height_exchange,test_graph_height_scale,test_rank_lattice,test_order_statistics,test_binomial_deficit,test_pruning,test_box_model,test_crossing_scaling)
    results={f.__name__:f() for f in tests}
    for name,result in results.items(): print(f'PASS {name}: {result}')
    print('PASS all exact arithmetic and finite-model tests. NOT a Lean replay; geometric existence remains outside these tests.')

if __name__=='__main__': main()
