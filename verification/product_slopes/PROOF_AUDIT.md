# Final purity and product slopes — independent proof reconstruction
Date: 2026-12-30. Upstream: constantterm/gln, commit 2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474.
Scope: five requested declarations, with every intermediate product-slopes lemma included. Source-level reconstruction plus separately implemented exact tests. No result in this report is a Lean or con-ron replay.

## 1. Pinned evidence and dependency boundary

* [SlopeSpread.lean](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/Foundations/ChargedBits/SlopeSpread.lean): named (9), likely_le (15–36), both_named_le (38–58), both_le (60–76), pure (78–85).
* [ProductSlopes.lean](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/Foundations/ChargedBits/ProductSlopes.lean): Pure (13–17), Quot/Near/heavy (19–28), weight bound (32–46), exists_near (48), error removal (51), subDegree_le_of_near (58–100), rk_corner (102), corner upper bound (109), subDegree_tens (116), corner equality (123), near_tens (129).
* import_graph.json gives 38 local modules, no missing paths, external Mathlib. source_manifest.json records source blob SHA and checks every import against that graph. This is **not** a declaration-level dependency certificate.
* AuditProductSlopes.lean requests transitive kernel axiom lists. Run with the pinned upstream Lean project, using lake env lean /path/to/AuditProductSlopes.lean. This has **not** been executed here. Check toolchain and source commit; retain stdout, stderr and exit status. Check for sorryAx and nonstandard project axioms. Even a standard axiom list does not discharge explicit typeclass hypotheses.

### Foundational contract (not unconditional assertions of model existence)

Write r for rank, d_D for subdegree, boundedness for Bd. Lin supplies an underlying additive group and admissible subobjects closed under top, intersection, integer-matrix images/preimages. Sum, zero, and intersection of tensor rectangles follow from this matrix calculus, not ordinary tensor products of abstract modules. Ranked (LinearAlgebra/Rank.lean:8–12) gives unit rank 1, rank-nullity and strict rank monotonicity; hence modularity r(A+B)+r(A∩B)=r(A)+r(B), r(top)=cardinality, and d(A,B)=r(A)+r(B)-2r(A∩B). Complete gives completeness of the rank metric. Sited (Defs/TensorSubobjectAxioms.lean:13–28) adds permutation embeddings and countable supports fixed by permutations. The site is uncountable. On S means there exists a countable support contained in S. Copies/move embeddings, rank preservation, and exists_apart allow disjoint positions. Divisors are a real vector sublattice, with positive linear degree; integrality of integer matrices means nonzero entries cannot move larger divisor weights into smaller ones.

Deg (NearlyNonpositiveDegrees.lean:8–17) specifies a bounded class, zero bottom, zero degree on zero-divisor unit, the integral-matrix fibre inequality, constant divisor shift by rank times divisor degree, and locality for lattice-disjoint divisor changes. For a matrix f satisfying integrality,
  d_D(X)+d_E(Z) ≤ d_D(X∩f⁻¹Z)+d_E(fX+Z).
Using f=id proves degree supermodularity; block projection and inclusion give direct-copy degree identities. In particular on k×l:
  d_{E+D}(P.left)=l d_E(P)+r(P)d_D(top);
  d_{E+D}(Q.right)=k d_D(Q)+r(Q)d_E(top).
Neither uses tensor degree multiplicativity. Exact (143–145) adds completeness, d_0≤0 on Bd, and closed bounded upper-level sets of d_0. The spread estimate controls d_D−d_0 in rank distance. Symmetric guarantees degree and boundedness invariance under site permutations. Approx and Good carry the ring action graphs, site locality, far commutation, swaps, nonnegative morphism test degrees and summable fines; IndexedApproximation adds named bounded subobjects on permitted supports. Final (PreservedSubspaces:17–19) supplies optimality and density of names. These are hypotheses, not axioms added by the five declarations.

The prior conditioning and tilted-piece audits reconstruct the necessary quotient and induction interfaces. The upstream names/merits construction uses well-founded stage order and lexicographic optimality. Exact and compactness of real intervals enter at different points: exact supplies maxima and cuts through upper semicontinuity/completeness; compactness of [-R,R] makes an eventual estimate uniform in a real parameter. No compactness of the subobject space is silently assumed.

Dependency outline:
    Lin → Ranked → metric/Complete → Deg + Exact → Tilt / Max / Cut
    Sited + Symmetric + Rules + Approx + Good → IndexedApproximation
    subquotient rank + conditioning + degree supermodularity → TiltedPieces
    Optimal + stages + density → Final.cov_eq_zero
    Final.cov_eq_zero + likely_le + weighted pieces → Final.both_le
    exists_apart + Final.both_le + Final.cov_eq_zero → Final.pure
    Pure + Exact + heavy projection + Cut ramp inequality
      → subDegree_le_of_near → corner upper bound → subDegree_tens
      → corner equality → near_tens

## 2. Final.both_le: full transport of an affine upper envelope

Let u=(E,Z_0,Z_1,A,w), t=(D,W_0,W_1,T,v); their value on a subobject B is
  u(B)=d_E(B)+A Σ_i r(B∩Z_i)+w r(B).
On the product, both(u,t;U)=d_{E+D}(U)+A Σ_i r(U∩Z_i.left)+T Σ_i r(U∩W_i.right)+(w+v)r(U).
Here the two sides are moved to even/odd disjoint sites in Final.both_le. A,T≥0. Suppose H: u(Y)+μr(Y)≤h(μ) for every bounded Y and |μ|≤bound(t)+1. Suppose mean: for EVERY cut c of t, Σ_j λ_j h(μ_j)≤M. Each nonconstant step of the cut has λ_j=r(P_j)−r(P_{j+1})>0 and μ_j=[t(P_j)−t(P_{j+1})]/λ_j. Maximality of t(P)−s r(P) at consecutive grid points gives s_j≤μ_j≤s_j+ε and |μ_j|≤bound(t)+ε. Telescoping yields Σλ=card α=N, Σλμ=t(top). Thus on mesh≤1, H is applicable.

### 2.1. Named approximation (likely_le)
Replace the two Z_i by named term evaluations via a coordinate equivalence Fin n≃κ. For a fixed ν, use a fresh name with merit
  F_B(V)=u_B(V)+νr(V)+β r(V)^2, β>0.
The stage-optimality and previous-stage preservation supplied by stages (Conditioning:156–166) give on the filter of conditioned pieces, simultaneously for every bounded V, F_B(V)≤F_ω(X)+β for a named bounded X in the limit. This is the eventual degree-rank upper-bound lemma (NamesAndMerits:171–178) applied with the strict slack β. For |μ−ν|≤β,
  u_B(V)+μr(V)
  ≤ u_ω(X)+μr(X)+β+β[r(X)^2−r(V)^2]+(μ−ν)[r(V)−r(X)]
  ≤ h(μ)+β(1+n²+2n).
The final inequality uses 0≤r≤n and discards the nonpositive −βr(V)^2 term. Choose β>0 with β(1+n²+2n)<δ. Cover compact [-R,R] by the closed β-neighborhoods, each containing a relative open neighborhood. Finite intersection in the filter gives the assertion uniformly for all μ. Pointwise eventual estimates alone would NOT suffice for μ_j varying with cuts; the finite-cover step is essential.

### 2.2. Weighted averaging (both_named_le)
For each piece let U_j=induce_j(U) in its normalized subquotient. The already reconstructed TiltedPieces:158–173 gives
  Σ λ_j r(U_j)=r(U),
  (t.right E)(U)≤Σ λ_j[d_E(U_j)+μ_j r(U_j)].
The containment down_j(val_ω(s))≤val_j(s) follows by recursion over terms (Conditioning:34–41). Monotonicity of induced subspaces then bounds every intersection
  r(U∩Z_i.left)≤Σ λ_j r(U_j∩Z_{i,j}).
Hence
  both(u,t;U) ≤ Σ λ_j[u_j(U_j)+μ_j r(U_j)].
The likely_mean lemma (LexicographicMaximum:80) controls the aggregate excess of the right-hand summands over h(μ_j) by arbitrarily small γ: typical pieces have excess≤δ by §2.1, exceptions have weighted mass tending to zero; there is a uniform upper bound for the excess on mesh≤1. Indeed h(μ)≥0 by testing bottom; j.err≤1 gives d_E≤(spread(E)+1)n, intersections≤n, and |μ|≤bound(t)+1. The uniform bound is (spread(E)+1)n+2An+|w|n+(bound(t)+1)n. For any γ choose δ and exceptional mass small enough, using Σλ=N. Existence of cuts of arbitrarily small positive mesh (Tilt.Max.exists_cut) and NeBot of the cut filter give a witness with both properties. Thus both≤M+γ, whence both≤M. This needs neither continuity of h nor a probability-normalization that would divide by N=0; weights are nonnegative, total N. For N=0 all sums are zero.

### 2.3. Density and removal of names (Final.both_le)
For η>0 choose named Z_i* at distance <η from Z_i (dense_reindex). The rank-intersection inequality
  |r(V∩A)−r(V∩B)|≤d(A,B)
follows from rank being 1-Lipschitz and the intersection metric inequality. The two terms of u change by at most 2Aη, so h*=h+2Aη is valid. Since total weight N, its cut mean bound becomes M*=M+2ANη. After applying §2.2, lifting by left repeats the metric distance N times (and move preserves distance); undoing the name approximation costs another 2ANη. Therefore
  both(u,t;U)≤M+4ANη for every η>0.
Let η→0. This gives Final.both_le, including zero coefficients or dimension. No assumption that the supremum of a degree function is continuous in arbitrary named variables: only rank-intersection terms are approximated.

## 3. Final.pure
For disjoint supports S and S^c, Covariances:82 defines the exact defect
  cov(Y,X)=r(Y.tens X)−r(Y)r(X).
Final.cov_eq_zero (PreservedSubspaces:117ff) uses stages, harmlessness of term evaluations, density, continuity of covariance and reindexing. Hence r(Y.tens X)=r(Y)r(X). This is the first Pure field, not an assumption of degree multiplicativity.

For its other field, exists_apart (Covariances:67–74) furnishes one embedding e moving both families simultaneously, mapping S-supported Z_i to move even Z_i and S^c-supported W_i to move odd W_i. The construction is an injective site map using disjoint even/odd ranges; support invariance is necessary. Move preserves rank, degree on bounded objects, and intersections as well as the left/right operations. Apply §2 to move e U and rewrite to original coordinates. This proves the second Pure field. It is stronger than rank multiplicativity alone. Pure is a proposition with two fields; the latter is not imported as an assumption into Final.pure. ProductSlopes uses both explicit fields only downstream. The argument remains conditional on an actual Exact IndexedApproximation with Final.

## 4. ProductSlopes: auxiliary heavy penalty estimate
Let P=Y'⊆Y, Q=X'⊆X bounded, with the two families oppositely supported (Quot). Define Near(E,P,Y,b,m) to mean for ALL bounded P⊆Z⊆Y:
  d_E(Z)−d_E(P)≤b[r(Z)−r(P)]+m.
The proof allows arbitrary real slopes, not only nonnegative. Stability (Tilt:14–22) states for every m>0 there exists A'≥0 with d_E(Z)≤d_E(Y)+m+A'd(Z,Y). It follows by a local upper bound for d_0 from Exact.closed, d_0≤0 globally, and the spread Lipschitz estimate; use the global bound outside a radius δ, with coefficient spread−d_0(Y)/δ≥0. Applying at P gives Near with positive error (Quot.exists_near).

For a heavy tilt H=(E,{P,Y},A,w−A), let Z=(V∩Y)+P. Boundedness and P⊆Z⊆Y follow by closure. With |μ|≤R, set q=r(V∩Y), p0=r(V∩P), p=r(P), v0=r(V), z=q+p−p0. Apply supermodularity twice:
  d_E(V)+d_E(Y)≤d_E(V∩Y)+d_E(V+Y);
  d_E(V∩Y)+d_E(P)≤d_E(Z)+d_E(V∩P).
Apply stability at Y and P at error m/2 and constants A_Y,A_P. Distances in nested pairs are r(V+Y)−r(Y)=v0−q and r(P)−r(V∩P)=p−p0. Thus
  d_E(V)≤d_E(Z)+m+A_Y(v0−q)+A_P(p−p0).
Choosing A≥A_Y+A_P+|w|+R and expanding the heavy tilt gives
  H(V)+μ v0 ≤ A p+d_E(Z)+(w+μ)z+m.
Indeed the difference of upper bound minus expanded LHS after degree estimate is
  (A−A_Y−w−μ)(v0−q)+(A−A_P+w+μ)(p−p0)≥0.
This proves exists_weight_bound₂ without a tensor degree formula.

## 5. subDegree_le_of_near: reconstruct the quantitative inequality

Let π=r(P), f=r(Y)−π, q=r(Q), x=r(X), N=card α, v0=r(V), C=P.tens X, L=C+Y.tens Q, U=Y.tens X. Assume L⊆V⊆U, Bd V, Near for Y with (b,m), for X with (a,m), m>0. For f=0, strict monotonicity forces P=Y, L=U=V=C, and the inequality is immediate. For f>0 let A' be a stability coefficient at Y with error m. Choose
  B>max(0,b+A',[bf+m−(d_E(Y)−d_E(P))]/f),
  ρ=[bf+m−(d_E(Y)−d_E(P))]/B.
Near at Y gives numerator≥0; hence 0≤ρ≤f and
  ρB=bf+m−(d_E(Y)−d_E(P)).
No division by zero occurs.

Construct t=heavy(D,Q,X,T,−(b+a)) using weight bound over |μ|≤B+|b|; construct u=heavy(E,P,Y,A,0) with range bound(t)+1. Define the convex two-ramp envelope
  h(μ)=Aπ+d_E(P)+3m+πμ+(f−ρ)(μ+b)_+ +ρ(μ+b−B)_+,
where z_+=max(z,0). We need H and mean from Pure.both_le, not a tensor degree identity.

### 5.1. H, in two rank ranges
Heavy projection gives a Z in [P,Y]. Write k=r(Z)−π. Combining it with Near gives bound
  u(V')+μr(V') ≤ Aπ+d_E(P)+πμ+2m+(μ+b)k.
For k≤f−ρ, bound (μ+b)k by (f−ρ)(μ+b)_+; all remaining terms of h are nonnegative. For k≥f−ρ, stability at Y gives
  d_E(Z)−d_E(P)≤bf+2m−ρB+A'(f−k)
                 ≤bk+2m+B(f−k−ρ).
Then the heavy projection upper bound becomes
  Aπ+d_E(P)+3m+πμ+(f−ρ)(μ+b)+(k−f+ρ)(μ+b−B).
Both coefficients are nonnegative, and k−f+ρ≤ρ. Replace by positive parts to get h(μ). Stability is used at the upper endpoint; Near alone is not enough for this sharper envelope.

### 5.2. Mean of the two ramps
For any Cut c and s∈[0,B], Tilt:190–208 proves
  Σ_j λ_j(μ_j−(s−b))_+ ≤ t(Z*)−(s−b)r(Z*)
for some bounded Z*. Reason: the positive differences of the cut values of t−(s−b)r form a terminal segment, because if a difference is negative then the grid position is ≤s−b, and every earlier step has nonpositive difference. They telescope. The source proves this by induction, keeping a maximizing suffix witness. Applying the heavy projection estimate at μ=b−s (valid by |b−s|≤|b|+B), then Near on [Q,X], then r(Z)≥q and s≥0 gives
  Σ λ_j(μ_j+b−s)_+ ≤ (T−a−s)q+d_D(Q)+2m.
Combine the cases s=0,B with the nonnegative coefficients f−ρ,ρ. With Σλ=N and Σλμ=t(top),
  Σλ h(μ_j) ≤ M
  M=(Aπ+d_E(P)+3m)N+π t(top)
      +f[(T−a)q+d_D(Q)+2m]−ρBq.

### 5.3. Extract the degree estimate from Pure.both_le
Apply that field to W=V+P.left, not directly to V. Because V lies in [L,U],
  V∩P.left=C, W⊆Y.left, P.left⊆W,
  r(W)=v0+πN−πx  (modularity and Pure.rk_tens),
  r(W∩X.right)≥v0,
  r(W∩Q.right)≥r(Y)q.
Supermodularity and the direct-copy degree identity give
  d_{E+D}(W) ≥ d_{E+D}(V)+N d_E(P)+π d_D(top)−d_{E+D}(C).
The both-value expands as
  both(u,t;W)=d_{E+D}(W)+AπN
     +T[r(W∩X.right)+r(W∩Q.right)]−(b+a+T)r(W).
Also t(top)=d_D(top)+T(q+x)−(b+a+T)N.
Substitute these expressions into both≤M, cancel AπN, N d_E(P), π d_D(top), and T terms. The result before substituting ρB is
  d(V)≤d(C)+f d_D(Q)+(−a f−ρB)q
                     +(b+a)(v0−πx)+ (3N+2f)m.
Using −ρB=d_E(Y)−d_E(P)−bf−m gives
  d(V)≤d(C)+f d_D(Q)+(d_E(Y)−d_E(P))q
        +(b+a)(v0−πx−fq)+(3N+2f)m−mq.
Discard −mq≤0. This is exactly subDegree_le_of_near; the extra m q slack appears explicitly in the Lean linear_combination. It never invoked degree multiplicativity.

## 6. subDegree_tens: exact degree of a tensor rectangle
First modular rank and the identity
  (P.tens X)∩(Y.tens Q)=P.tens Q
give r(L)=πx+fq via Pure.rk_tens (rk_corner). Apply §5 to V=L and choose positive-error Near slopes from stability for each m>0. The slope term is identically zero regardless of the potentially unbounded dependence b(m),a(m). Let m→0:
  d(L)≤d(P.tens X)+f d_D(Q)+(d_E(Y)−d_E(P))q. (★)
This is subDegree_tens_sup_tens_le.

Use ★ twice with nested pairs:
* P=0, upper Y; lower X and upper top on second side. Then L=Y.tens X, d(0)=0, and d(Y.tens X)≤r(Y)d_D(X)+r(X)d_E(Y).
* P=Y, upper top on first side; lower X and upper top on second side. Then L=Y.left+X.right and C=Y.left. ★ yields
  d(Y.left+X.right)≤d(Y.left)+(k−r(Y))d_D(X)+(d_E(top)−d_E(Y))r(X)
  with k=card κ.
Supermodularity gives d(Y.left)+d(X.right)≤d(Y.tens X)+d(Y.left+X.right).
Use d(X.right)=k d_D(X)+r(X)d_E(top) to obtain the reverse inequality. Therefore
  d_{E+D}(Y.tens X)=r(X)d_E(Y)+r(Y)d_D(X).
The two applications are supported because top and bottom have empty supports. No recursive use of subDegree_tens occurs. The direct-copy degree is not the desired tensor formula.

## 7. near_tens: exact slope of a tensor quotient
Supermodularity applied to C=P.tens X and Y.tens Q, with their intersection P.tens Q, and §6 yields the reverse of ★. Consequently
  d(L)=d(C)+f d_D(Q)+(d_E(Y)−d_E(P))q.
Now assume Near(E,P,Y,b,0), Near(D,Q,X,a,0), fixed a,b. They imply Near with any m>0. §5, corner rank and corner degree imply
  d(V)−d(L)≤(a+b)(r(V)−r(L))+(3N+2f)m
for every bounded L⊆V⊆U. Let m→0, holding slopes fixed. This proves near_tens. It is a one-sided slope bound on an interval, not a statement of equality for every intermediate subobject.

## 8. Independent exact tests and falsification controls
Run python3 exact_tests.py (standard library only). The test is a finite scalar F2 model: admissible subspaces are all subspaces; integer matrices act modulo 2; rank is ordinary dimension; site action trivial; bounded class all; divisor lattice may be taken as one real coordinate (integer test values). For integer weights w,
  d_w(V)=min(w)r(V)+Σ_{k=min(w)+1}^{max(w)} r(V∩span{e_i:w_i≥k}).
This is computed independently, not using a claimed tensor identity; rank-nullity on the induced filtration gives fibre inequality. In the scalar lattice the disjoint-change locality is trivial. Metric is discrete at fixed arity and zero divisor degree is zero, so Exact holds. Tensor rectangles are formed by enumerating column and row constraints, not by a dimension formula. All 5 subspaces in arity 2 and 67 in arity 4 are enumerated, as are all 12 nested pairs of arity-2 subspaces. Tests include 81 weight pairs and every intermediate subspace between each corner and upper tensor. Slopes are calculated from all bounded choices of V in the smaller intervals; positive-error and zero-error checks do not presuppose the conclusion. Tilt cuts are independently constructed by maximization on a rational grid; 27 tilts include non-coordinate anchors and signed rank weights, and all 729 ordered pairs are tested on every arity-4 subspace. A chosen cut's envelope bound is tested (stronger than needed if the all-cut maximum is larger); arbitrary continuous-cut and filter constructions are not simulated. All 16 scalar 2×2 matrices and compatible weight pairs are tested for degree/rank fibre. Heavy estimates and two-ramp upper envelopes are verified with rational arithmetic. The finite test is not a construction of the GLN ring action or a proof of Final in general.

Results: 219,761 assertions passed (test_run.txt). Negative controls demonstrate failure of rank factorization in a normalized internal F2² model with a common proper line and trivial site action (rank 1/2 instead of product 1/4); this is a counterexample to Sited+Ranked implying Pure, not to Final.pure. An attempted slope bound without Near fails for positive divisor weights. The controls are not counterexamples to the theorems with their stated assumptions.

## 9. Gap assessment and status
No decisive mathematical contradiction or circular dependency identified in the five displayed arguments. Nontrivial checks: positivity of weights and β and B; f=0 branch; ρ in [0,f]; both signs of a,b; uniformity in μ via compactness; exception mass and uniform upper bound; density replacement errors; correct use of W rather than V; rank and corner cancellations; independence of the m-limit coefficient from the chosen slopes; disjoint support and Bd hypotheses.

Remaining proof obligations: independently prove the full Final existence pipeline (including preservation of named operations, lexicographic filter existence, exactness and completeness and initial model); verify every imported lemma and constructive interpretation, not just imports and prior conditional reconstructions; execute declaration-level axiom diagnostics and independent kernel checker. Finite analogues cannot validate an infinite-dimensional filter or transfer argument. 38 modules are mapped/checked at source level, not certified at kernel level. con-ron's two previously pending checks remain pending; no CLAWS result has been received in this investigation. No implication that the generalized Weil bound or BSD is proved by this audit.
