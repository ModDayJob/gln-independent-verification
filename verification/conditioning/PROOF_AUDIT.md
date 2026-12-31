# C-006 — Conditioning, stage induction and covariance elimination

Upstream pinned commit `2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474`. This is a conditional reconstruction of the mathematical argument, not kernel execution, an unconditional existence proof, or verification of the generalized Weil bound. The previous geometry, charged-bit and ultralimit records are unchanged.

## Source map

- `GaussianModel/Foundations/ChargedBits/Conditioning.lean` lines 43–66 (weighted score inequality), 79–105 (likely filter), 108–122 (`cov_nonpos`), 124–154 (`step`), 156–166 (`stages`), 168–175 (`harmless_fibre`), 177–195 (harmless class and terms).
- `Tilt.lean` lines 100–182: nested maximizers, positive weights, mesh and mean-slope bounds, telescoping and summation by parts.
- `TiltedPieces.lean` lines 139–185: conditioned error, rank deviation and degree inequality. These are **inputs** to this audit; construction of its subquotient structures and the degree inequality must still be independently checked.
- `NamesAndMerits.lean` lines 91–101, 126–146: well-founded stage order and merit, with a strictly positive quadratic coefficient.
- `LexicographicMaximum.lean` lines 67–106: weighted likely filter, uniform score bound, excess/deficit.
- `NearlyNonpositiveDegrees.lean` lines 25–36 and `Covariances.lean` lines 76–104: fibre identities, disjoint-support covariance, continuity and symmetry.
- `PreservedSubspaces.lean` lines 17–41, 111–133: final optimality/density and extension to arbitrary subspaces. Existence of the restricted final structure is not re-proved here.

All paths after the first are relative to `GaussianModel/Foundations/ChargedBits/`. Line references use the fetched pinned source.

## 1. Weighted conditioning, exactly

Fix a named stage r. Let M = card(alpha), beta = r.beta > 0, a_t = tilt coefficient, and let P_0=top >= P_1 >= ... >= P_N=bottom be the cut. For strict steps j put w_j = rk(P_j)-rk(P_{j+1}) > 0, s_j = s_0+j*epsilon, mu_j = (val(P_j)-val(P_{j+1}))/w_j. Then sum w_j=M and s_j <= mu_j <= s_j+epsilon, by optimality of P_j and P_{j+1} at their respective slopes. Repeated cut steps are omitted and contribute zero to telescoping.

Write C(Y)=cov(X_r,Y), delta_j=rk(down_j X_r)-rk(X_r), D_j=score_r(B_j)-score_r(omega), and A=sum_j w_j D_j. The source's rank identity gives w_j delta_j=C(P_j)-C(P_{j+1}). Since covariance with top and bottom is zero, sum w_j delta_j=0. The source's degree inequality and monotone ranks of evaluated terms establish (the weighted score inequality in Conditioning.lean):

    A >= a_t sum_b C(Z_b) + sum_j w_j (beta delta_j^2 - mu_j delta_j).       (1)

Indeed the quadratic merit change is beta[(rk X+delta)^2-(rk X)^2]=beta delta^2+2 beta rk(X) delta; the linear deviation and the weighted change in the two term-rank contributions vanish after summation using the rank identity for each term. The degree contribution is bounded below by the tilt correction and -sum w_j mu_j delta_j as supplied by `le_sum_down`. No normalization to probability mass 1 is needed; M is the fixed total mass.

For any d<0 at reference score zero, the mass of scores x<d obeys

    (-d) sum_{x_j<d} w_j <= sum w_j max(x_j,0) - sum w_j x_j.

If scores have an eventual uniform upper bound and the positive deviation is asymptotically zero in the likely filter, the positive excess sum tends to zero: bound it by M*delta + max(bound,0)*mass(x>delta), then choose delta small. If the signed mean is eventually >= -gamma for each gamma>0, the deficit mass therefore tends to zero. This reproduces `likely_excess` and `likely_ge` and explains why `Keeps` follows. Uniform upper bound is essential: mass 1/n at score n and 1-1/n at score -1 has signed mean 1/n and vanishing oversized-tail mass, but the mass below -1/2 tends to one. The source supplies a uniform bound using Err <= 1, rank bounded by card and fixed coefficients.

## 2. Nonpositive covariance by a small tilt

Choose both tilt subspaces to be Z, all divisor coordinates zero, tilt coefficient a>0, linear tilt zero. Exactness gives a tilt bound 2a. For cuts of mesh epsilon<=a, |mu_j|<=3a. Complete the square:

    beta delta^2 - mu delta = beta (delta-mu/(2 beta))^2 - mu^2/(4 beta)
                             >= -9 a^2/(4 beta) >= -9 a^2/beta.

The proof uses the weaker last bound. Assuming the tilt pieces retain all earlier stages, optimality and the likely bound give A<=a^2 eventually. The cut filter is nontrivial because maximizers occur in arbitrarily fine cuts. Apply (1):

    2 a C(Z) <= (1+9 M/beta) a^2.

If C(Z)>0 choose a>0 with a(1+9 M/beta)<C(Z). Dividing by a contradicts this inequality. Thus C(Z)<=0. The quantifier is important: the earlier-stage hypothesis must hold for every positive a, not just a fixed tilt coefficient.

## 3. Vanishing variance forces all maximizer covariances to vanish

Suppose both tilt input covariances are zero and C(P)<=0 for every maximizer of the tilt. Summation by parts, with endpoints zero, gives

    sum_j s_j (C(P_j)-C(P_{j+1})) = epsilon sum_{k=1}^{N-1} C(P_k) <= 0.

Let e_j=mu_j-s_j in [0,epsilon]. For epsilon^2<=beta*eta the inequality

    e_j delta_j <= beta delta_j^2/2 + eta

follows from (beta delta_j-e_j)^2>=0 (in fact eta/2 suffices). Applying (1) and the sign of the sum with s_j gives

    A >= beta/2 * V - M eta,   V=sum_j w_j delta_j^2 >=0.                  (2)

Given gamma>0 choose eta>0 with M eta<gamma (possible also M=0). Then A>=beta V/2-gamma eventually. By the previous likely-filter argument this gives `Keeps`. Optimality separately gives A<=gamma eventually. Hence V tends to zero: for any eta'>0 choose gamma=beta eta'^2/4 so V<=eta'^2. For a particular maximizer Y, arbitrarily fine cuts contain Y; select one from the two eventual estimates and this frequent occurrence. Telescoping and the elementary inequality eta'|delta| <= eta'^2+delta^2 give

    eta' |C(Y)| <= eta' sum_j w_j |delta_j| <= M eta'^2 + V <= (M+1) eta'^2.

If |C(Y)|>0, choose eta'<|C(Y)|/(M+1), contradicting the result. This argument does not interchange an unbounded number of cut pieces with any limit; the estimates use total weight M uniformly.

## 4. Well-founded stage induction (`stages`)

The stage set is Option(Name): first is the negative total test defect; the other stages are ordered by lexicographic (term size, an injective cardinal index). The source supplies a well-founded strict order using the Mathlib well-order on these indices. This is not induction on a finite list or on term size alone. The claim is a conjunction for *every* tilt t: if all named stages <=i have zero covariance with both tilt inputs, then (i) the tilt keeps score i and (ii) every maximizer has zero covariance with each name at stage i.

Base i=first: `sum_fine` gives sum_j w_j fine_k(B_j)<=M fine_k(omega) for every k. Positive summable terms allow summing this inequality, giving A>=0 for the first score (negative defect). No name occurs at first; `Keeps` follows by optimality and weighted mean.

Induction at named r: the lower-stage part of the hypothesis yields `Keeps` at all k<r.stage, thus the pieces are supported by the earlier-stage near-max filter. To prove nonpositivity C_r(Y)<=0 for every maximizer Y of t, construct a new tilt with both inputs Y and arbitrary a>0. For any k<r.stage and any u.stage<=k, the induction hypothesis applied to the *original* tilt at u.stage gives C_u(Y)=0. Therefore a second application of the induction hypothesis, this time at k to the new tilt, proves `Keeps k` for that tilt. The small-tilt argument of section 2 gives C_r(Y)<=0. The current stage input covariances vanish by hypothesis, so section 3 establishes both conclusions. Both induction invocations have strictly smaller stages; there is no appeal to covariance vanishing at the current r before it is proved. Generalizing t in the induction is indispensable.

## 5. Fibre inequality and harmlessness

For a linear map f and subspaces X,Z, put L=X intersect f^-1 Z and R=f X+Z. Rank-nullity and modular rank give rk L+rk R=rk X+rk Z. If A subset f^-1 B, use that identity on X intersect A and Z intersect B. Its left term lies in L intersect A, and its image-plus term lies in R intersect B. Consequently

    rk(X intersect A)+rk(Z intersect B) <= rk(L intersect A)+rk(R intersect B).

The `cov_fibre` theorem applies this to separated tensor factors and cancels the product-rank terms by rank_fibre. Thus C_r(Z)+C_r(Z')<=C_r(Z intersect f^-1 Z')+C_r(f Z+Z'). For harmless Z and Z', the left is zero. Induct on named stages: earlier stages already have zero covariance with both derived subspaces; section 2 and `stages` give nonpositivity at the current stage for each separately. Two nonpositive numbers whose sum is nonnegative are both zero. This proves `harmless_fibre` conditionally on the covariance inequality and the earlier-stage machinery. Top/bottom, maps, inverse images, intersections and site permutations preserve harmlessness by the indicated specializations. Term induction uses the graph covariance input and the fact that each named term is a maximizer of its own tilt (`max_X`). The term subexpressions appearing in that tilt are harmless by structural induction; section 4 then applies at every name stage. Distinguish this term induction from the stage induction above.

## 6. Extension to the full Final model

`Final` assumes optimality and density of the range of evaluated terms in each finite arity. Each named X_r has zero covariance with every harmless term by section 5, hence with every Z by density and continuity of covariance. To extend from named X_r to all X, it is not enough merely to assume terms are named. The source proves named density separately: for Y=map_p(val S), choose a name whose two tilt inputs are both Y, divisor zero, coefficient a a large natural number, linear coefficient -a, beta=1. Its optimal X satisfies

    dg0(Y)+a*rk(Y)+rk(Y)^2 <= dg0(X)+a(2*rk(X intersect Y)-rk(X))+rk(X)^2.

Thus, for d(X,Y)=rk(X)+rk(Y)-2rk(X intersect Y), exactness dg0(X)<=0 and rk(X)<=n imply

    a*d(X,Y) <= n^2 - dg0(Y).

Choose a>(n^2-dg0(Y))/epsilon and obtain d(X,Y)<epsilon. Taking p=identity proves every evaluated term lies in the closure of named evaluations in its finite arity. The fibre inequality with an invertible reindex map and Z'=bottom shows covariance cannot decrease on reindexing; applying the same argument to the inverse shows equality. By density in arbitrary finite arities, closedness of the zero-covariance condition and covariance symmetry, C(X,Z)=0 for arbitrary X,Z in the Final model. This is exactly the scope of `Final.cov_eq_zero`, not a proof that the original input approximation has zero covariance.

## 7. Independent tests and boundaries

`exact_tests.py` enumerates all five subspaces (including non-coordinate lines) and all 16 endomorphisms of F_2^2, all admissible flag pairs, finite rational instances of the weighted inequalities and two substantive counterexamples to dropping hypotheses. Run `python3 exact_tests.py`. See `test_run.txt` for the executed output. The finite subspace theorem tests rank/flag identities, not the existence of the charged-bit model or its abstract tensor transfer. The algebraic bounds are proved above; test counts are not a proof of the universal result.

No circularity or inequality-sign error identified in these conditioning arguments under their input assumptions. Still open: independent proof of construction and compatibility of the conditioned subquotients (TiltedPieces), of existence/selection, and of the exact/dense final structure (`exists_kept`); full Lean kernel replay; subsequent pure slope bound for arbitrary admissible subobjects; semantic equivalence to the classical target. Do not treat this as closing the entire C-006 claim or generalized Weil bound.
