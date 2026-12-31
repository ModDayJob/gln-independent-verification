# Conditioned subquotients: independent audit of the five TiltedPieces lemmas

Pinned upstream: `constantterm/gln` commit `2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474`. Target `GaussianModel/Foundations/ChargedBits/TiltedPieces.lean` (see `source_manifest.json` for exact fetched blob IDs). All mathematical claims in this audit are conditional on the explicit foundational structures below. This is not a Lean kernel replay or an existence proof for the original GLN model. No original source modified.

## 1. Source and foundational boundary

The transitive source import closure contains 28 local modules, no missing modules, and external import Mathlib, as recorded in `import_graph.json`. This is a source-level graph, not the kernel's actual declaration-level dependency graph. The exact logical axiom report still requires running `AuditTiltedPieces.lean` in the pinned original build environment.

Relevant source files (all relative to `GaussianModel/Foundations/`):

| File / lines | Foundational role |
|---|---|
| LinearAlgebra/Basic.lean 7–27, 68–81, 104–119 | integer matrices, naturality, additive groups and admissible subgroups; intersection, image, preimage closure; sum derived |
| LinearAlgebra/Rank.lean 8–12, 18–43, 47–87 | unit normalization, rank-nullity, strict monotonicity; modular rank and replication derived |
| LinearAlgebra/Homomorphisms.lean 8–35, 52–102, 108–172 | bounded class closure; lax maps, homomorphisms, rank-preserving embeddings |
| Defs/TensorSubobjectAxioms.lean 8–45 | sites = real numbers, countable supports, permutation action, divisor lattice, linear positive divisor degree, matrix integrality |
| Sites/Supports.lean 10–53, 105–132, 189–196 | extend countable partial injections to permutations; nonempty large-set filter; support congruence |
| ChargedBits/Covariances.lean 9–65, 76–83 | limiting-but-eventually-constant move maps; separate site halves; covariance definition |
| ChargedBits/NearlyNonpositiveDegrees.lean 8–17, 25–84, 112–129 | degree structure, fibre axiom; tilt-rank inequality, product degrees, Err.of_unit |
| ChargedBits/ApproximateActions.lean 8–39, 48–70 | Approx carries ranked/sited/degree/symmetric structures and local ring representation; invariance of degrees under move; separated graphs preserve odd pieces |
| ChargedBits/RingActionGraphs.lean 113–141 | descent of ring actions to invariant quotients |
| Ultralimits/Subquotient.lean 8–179 | quotient group, admissibility via lifts, interval isomorphism and lax induction |
| Ultralimits/SubquotientRank.lean 11–54 | positive width, inherited rank and exactness, induced rank, metric completeness if ambient complete |
| ChargedBits/Tilt.lean 25–79, 100–182 | tilt fibre and supermodularity; both replication identities; cut maximizers; strict widths, mean slopes, telescoping |
| ChargedBits/TiltedPieces.lean 9–137 | moved tilt, quotient construction, Sited/Deg/Symmetric instances, boundedness and graph action |
| ChargedBits/TiltedPieces.lean 139–182 | five target lemmas and auxiliary sum_rk_induce |

The structural axioms are **parameters**, not new global Lean `axiom` declarations. `Lin` consists of an abelian group M and an admissible collection of additive subgroups of finite coordinate powers M^I, closed under top, meet, integer-matrix image and inverse image. Sum is obtained as the image of the product under addition; bottom is the image of zero. Group quotient laws and modularity of subgroup lattices are ordinary algebra. `Ranked` provides a real rank r normalized by r(M)=1, strictly increasing on strict inclusions, and r(U intersect ker f)+r(fU)=r(U). The rank lattice law follows by applying this to (x,y) -> x+y on X times Y, whose kernel is the image of X intersect Y by x -> (x,-x). Product additivity follows from projection; repeated copies have r(A^I)=|I|r(A). Thus r(bottom)=0, r(top_I)=|I|, and modularity, without assuming field-vector-space dimension or independent tensors.

`Deg` supplies bounded class Bd (closed under top, meet, image and preimage), dg_D(bottom)=0, dg_0(top_Unit)=0, the fibre inequality, uniform divisor addition dg_(D+e)(X)=dg_D(X)+r(X)deg(e), and locality under disjoint divisor changes. Divisors form a real vector sublattice of real-valued functions with a positive real-linear degree. Integer matrix f is integral if nonzero coefficients only run from D_i<=E_k. This follows from the definition by testing individual integer coordinate vectors, and suffices for that definition by linearity. Identity integrality yields supermodularity of degree. Applying the fibre axiom to an integral isomorphism and its inverse gives degree invariance; applying it to complementary coordinate projections and inclusions proves product-degree additivity. Replication then gives dg_(E_i+D_a)(U^I)=|I| dg_D(U)+r(U) sum_i deg(E_i) and dg_E(top_I)=sum_i deg(E_i). This derives the needed degree identities from the class fields, not from the final Weil bound.

`Sited` is a permutation-group action on admissible subspaces by rank-preserving homomorphisms; every subspace has a countable support on which agreement suffices to determine the action. Site=R is uncountable. Every injection on a countable subset extends to a permutation: map the countable subset to its countable image, then choose a bijection of complements (same infinite cardinality). For injection e of all sites, choose extensions on each countable support; any two agreeing there act the same. The source implements the resulting single move_e as an eventually constant family along the filter of countable supersets; finite intersections of eventual conditions realize preservation of meet/image/preimage/rank. This is neither a metric limit nor tensor multiplicativity. Splitting R into two equipotent disjoint copies defines even/odd; spare(g) acts by g on even and identity on odd. The `Symmetric` fields ensure Bd and dg invariant under all site permutations, hence under move_e for each given bounded X. In particular no `Tensor.rk_tens` axiom is assumed by these five lemmas. The covariance term must be retained until the later purity proof.

## 2. Tilt, maximizer and cut

Write the tilt as t=(D,Z_0,Z_1,a,b) with a>=0 and b real; set

    v(U)=dg_D(U)+a sum_h r(U intersect Z_h)+b r(U).

For a fibre f, r(X intersect f^-1 Y)+r(fX+Y)=r(X)+r(Y) follows by rank-nullity and modularity. If f sends A into B, applying the fibre rank identity to X intersect A and Y intersect B, then comparing inclusions, gives the corresponding intersection-rank inequality. Combine the degree fibre axiom, both intersection-rank inequalities multiplied by a>=0, and the exact rank equality multiplied by b (any sign). This proves `val_fibre`; the identity map gives v(X)+v(Y)<=v(X intersect Y)+v(X+Y) (`val_super`). In particular v(0)=0.

A maximizer at s is a bounded X maximizing v(X)-s r(X) among all bounded subspaces (not just one flag). If X,Y maximize at s<s', use their inequalities at X+Y and X intersect Y together with supermodularity and modular rank to obtain (s'-s)[r(Y)-r(X intersect Y)]<=0. Strict rank monotonicity forces Y subset X. Hence for cut P_0=top >= ... >= P_N=bottom with slopes s_j=s_0+j epsilon and epsilon>0, the adjacent distinct endpoints T=P_j and B=P_(j+1) give

    w_j=r(T)-r(B)>0,
    mu_j=(v(T)-v(B))/w_j,
    s_j<=mu_j<=s_j+epsilon.

Both inequalities follow by plugging B into top's maximality and T into bottom's maximality. Equal adjacent endpoints are omitted, contributing zero to undivided sums. Telescope: sum w_j=r(top)=m=|alpha| and sum w_j mu_j=v(top). For alpha empty there are no strict cuts and the ambient flattened zero-coordinate group is zero; all target aggregate sums are zero. A *given* valid cut is the hypothesis here. Existence of such cuts for every maximizer is separately supplied by Tilt.exists_max/Max.exists_cut under Exact (closed upper-level bounded degree, completeness, Err 0); it is not required as another premise for these five conditional statements, and we do not re-prove the Harder-Narasimhan completeness construction in this audit.

## 3. Construct the conditioned subquotient, rank and degree

For each j, now replace T,B by the odd-site moved endpoints (rank unchanged), and use W_E(U)=val((t.moved odd).right E,U) on I x alpha. Let B_I=B^I and T_I=T^I in M^(I x alpha). Form the actual additive quotient Q=T/B, with the surjection q_I:T_I -> Q^I and kernel B_I. Flattening identifies T^I with T_I. Declare a subgroup Y in Q^I admissible iff its lifted inverse image L(Y)=q_I^-1(Y) is admissible in the ambient structure. Then

    B_I <= L(Y) <= T_I,
    I_j(U)=q_I(U intersect T_I),
    L(I_j(U))=(U intersect T_I)+B_I=(U+B_I) intersect T_I.

The second equality is the modular law B_I<=T_I (verified elementwise by subtracting a member of B_I). Subgroup correspondence makes L injective, preserving meet and join, and gives inverse induction on the interval. For an integer matrix f:I->J let Fhat=f tensor identity_alpha, acting by the same f on columns. It preserves replicated endpoints and commutes with quotient maps. Lift of image is Fhat L(Y)+B_J; lift of preimage is Fhat^-1 L(Z) intersect T_I. Thus the quotient Lin is admissible, and induction is a lax map: it need not preserve all intersections or images, so no such stronger assumption is used. In particular down_j X = I_j((move_even X).left alpha).

Normalize rank by

    r_j(Y)=[r(L(Y))-|I|r(B)]/w_j.                                      (R)

Normalization at Unit gives 1, strict monotonicity follows from interval inclusion plus w>0. For rank exactness let V=L(Y), K=V intersect Fhat^-1 B_J. Then Fhat K=Fhat V intersect B_J and K intersect ker Fhat=V intersect ker Fhat. Rank-nullity gives r(K)=r(V intersect ker Fhat)+r(Fhat V intersect B_J). Lift of quotient image has rank r(Fhat V)+r(B_J)-r(Fhat V intersect B_J). Sum these equalities to get r(K)+r(lift(image Y))=r(V)+r(B_J). Subtract the replicated bottom ranks at both arities and divide by w: r_j(ker f intersect Y)+r_j(fY)=r_j(Y). The quotient Ranked axioms therefore follow from the ambient fields. Applying modular rank to (U intersect T_I)+B_I yields

    w_j r_j(I_j(U))=r(U intersect T_I)-r(U intersect B_I).                (RI)

It also gives the scaled lift distance, and induction is Lipschitz by intersect/join rank-metric inequalities; if ambient complete, lift a Cauchy sequence and induce its limit to get quotient completeness (SubquotientRank 31–54). Completeness is not needed for the five conclusions once the cut is given.

Define boundedness of Y by boundedness of L(Y). Closure follows from the lift rules; bounded endpoints imply every lift of an induced bounded U is bounded. Define

    g_j(E,Y)=[W_E(L(Y))-W_E(B_I)]/w_j - mu_j r_j(Y).                      (D)

This is the `Deg` instance in TiltedPieces 56–84. We check all fields:
- Bottom: lift is B_I, rank zero, so degree zero. Unit top and E=0: W_0(T)=v(T), W_0(B)=v(B) by moved/replicated merit invariance. Quotient rank 1, so degree is mu_j-mu_j=0.
- Fibre: for integral f:D->E, Fhat is integral for divisors D_i+t.D_a -> E_k+t.D_a since the same component is added on each column. The lifted flags are preserved since Fhat takes rows by additive combinations. Apply ambient tilted fibre inequality to lifts of X,Z. The inverse-image intersection simplifies to lift(X intersect f^-1 Z) because the domain lift is inside T_I. The image sum simplifies to lift(fX+Z) because the target lift already contains B_J. Subtract W_D(B_I)+W_E(B_J) on both sides, divide by w>0, then subtract mu_j times the quotient rank fibre equality: the conditioned degree fibre axiom follows.
- Uniform addition: changing E to E+c adds deg(c) r(L(Y)) in the first W term and deg(c)r(B_I) in the second. By (R) their difference divided by w is deg(c) r_j(Y). Flags and linear rank terms do not change.
- Locality: apply the ambient locality identity to L(Y) and B_I with the replicated divisor changes; subtract equalities, divide by w, and cancel the flag and rank corrections. The disjoint bounds remain the same after replication.

For the inherited `Sited`, spare(g) fixes both odd moved endpoints, hence induces a bijection of the interval of lifts. Transport it through the interval isomorphism to the quotient subspace lattices. Meet/image/preimage commute by the lift formulas and matrix naturality; rank preserved by (R). The action identity and composition descend through injectivity of lift. Any countable support S of L(Y) pulls back via even to a countable support in the quotient because odd sites are fixed by spare(g). Bounded class/degree invariant by the same calculation: moved odd flags are fixed, ambient W_E invariant, and the rank correction invariant. down commutes with quotient permutation by even/spare equivariance. No exchangeability or multiplicative rank has been assumed beyond the explicit action axioms.

For `piece : Approx`, graph of each ring action is first moved to even, and the odd moved T,B are invariant by Approx.keeps_odd (separate supports). Restrict the additive endomorphism to T and descend to T/B; existence and uniqueness follow because differences of representatives lie in B. Ring laws descend via surjectivity and the resulting graph equals induced graph, as checked by the preimage/lift identities in RingActionGraphs.subquot. The `far` condition descends using a countable support of a lift, pulled back along even: on the lifted support, separate the moved ring generator by extending its finite support to the even embedding. The swapped generator descends by the same support extension including the two swapped sites, using spare_swap. This verifies the abstract transfer scheme; the original source's `Approx.far`, `swaps` and initial representation remain required hypotheses, not consequences of rank alone. No claim that finite tests implement the full uncountable site moving machinery.

## 4. Target 1: J.err (TiltedPieces 139–150)

Work first at Unit. A bounded quotient Y lifts to a bounded H between B and T (identify Unit x alpha with alpha). Write q=r_j(Y). By (R), r(H)-r(B)=w q. The bottom B is a maximizer at s+epsilon after odd move; this follows globally from countable support extension and Symmetric, since one permutation agrees with odd on the tilt flags and any candidate can be pulled back by the inverse permutation. Therefore

    v(H)-v(B) <= (s+epsilon)[r(H)-r(B)]=(s+epsilon)wq.

By (D), W_0 on the Unit lift equals moved v; hence g_j(0,Y)<=(s+epsilon-mu)q<=epsilon q, since mu>=s and q>=0. Positivity of w forbids division by zero. (Additional consequence not needed by the source: top maximality at s gives g_j(0,Y)<=(mu-s)(1-q); jointly g_j(0,Y)<=epsilon min(q,1-q) at Unit.)

To extend to arbitrary finite I, induct on the number of potentially nonzero coordinates. At one selected coordinate k use the zero-divisor integral projection p and the degree fibre axiom with target bottom:

    g_j(0,Y)<=g_j(0,Y intersect ker p)+g_j(0,pY).

Both pieces bounded; kernel has one fewer active coordinate, image is Unit. Use inductive/Unit bounds and rank exactness to sum epsilon times their ranks = epsilon r_j(Y). Empty active set is bottom with degree zero. This is precisely Err.of_unit. It does not need epsilon times dimension of ambient space, and no product purity is involved. PASS conditional reconstruction.

## 5. Target 2: J.rk_down (152–153)

Let X_e=move_even X, U=X_e.left alpha. For V the original unshifted cut endpoint define C(X,V)=r(U intersect (move_odd V)^I)-r(X)r(V). This is the source covariance (tensor subobject is intersection of left and right). Since move preserves rank, (RI) gives

    w_j r_j(down_j X)=r(U intersect T_I)-r(U intersect B_I)
      = C(X,T_orig)-C(X,B_orig)+r(X)[r(T_orig)-r(B_orig)].

Subtract w_j r(X). The resulting identity is exactly

    w_j [r_j(down_j X)-r(X)] = C(X,T_orig)-C(X,B_orig).

No assumption of disjoint-support rank factorization. It holds even for unbounded X since only rank structure used. PASS conditional reconstruction.

## 6. Target 3: Cut.sum_rk_down (162), with sum_rk_induce (158–160)

Sum (RI) over strict cut pieces; repeated endpoints contribute zero. The intermediate intersections cancel, top is whole ambient and bottom intersection is zero. Thus sum_j w_j r_j(I_j(U))=r(U), for every U. Apply to U=X_e.left alpha; replication gives r(U)=m r(X), m=card alpha. Hence

    sum_j w_j r_j(down_j X)=m r(X).

This is a mass-weighted equality, not an unweighted sum or probability-normalized sum. Equivalently telescope the covariance differences in Target 2. PASS conditional reconstruction.

## 7. Target 4: Cut.le_sum_induce (164–173)

For bounded U define W=W_E. The ambient tilted function is supermodular. For a strict slice let V=U intersect T_I; V intersect B_I=U intersect B_I and V+B_I=L(I_j(U)). Applying supermodularity to V,B_I gives

    W(V)-W(U intersect B_I) <= W(L(I_j(U)))-W(B_I)
                            =w_j[g_j(E,I_j(U))+mu_j r_j(I_j(U))].

The equality is definition (D). All four subgroups are bounded by class closure. Sum over j and telescope on the left from W(U) to W(bottom)=0. Obtain

    W_E(U)<=sum_j w_j[g_j(E,I_j(U))+mu_j r_j(I_j(U))].

The direction is crucial: supermodularity yields <=, not >=. Equality is not automatic for arbitrary U. PASS conditional reconstruction.

## 8. Target 5: Cut.le_sum_down (175–182)

Choose U=(move_even X).left alpha for bounded X. By replication degree identity and rank r(U)=m r(X), expand

    W_E(U)=m dg_E(X)+r(X)dg_D(top)+a sum_h r(U intersect (move_odd Z_h)^I)+b m r(X).

Insert r(U intersect ...)=C(X,Z_h)+r(X)r(Z_h). Regroup deg, rank and flag terms:

    W_E(U)=m dg_E(X)+r(X)v(top)+a sum_h C(X,Z_h).

Apply Target 4 with I_j(U)=down_j X. Use telescoping sum_j w_j mu_j=v(top). Subtract r(X) sum_j w_j mu_j. This proves without remainder

    m dg_E(X)+a sum_h C(X,Z_h)
      <= sum_j w_j[g_j(E,down_j X)+mu_j(r_j(down_j X)-r(X))].

No tensor-purity assumption is available here; otherwise the covariance term would be zero. The covariance correction is essential, as the following fully valid finite-cut example shows.

### Explicit counterexample to omitting covariance

Take M=F_2^2 with r=dim/2, distinct lines A=<e1>, B=<e2>, trivial site action, zero divisor and degree g(X)=2[r(X intersect A)-r(A)r(X)]. This is a normalized supermodular degree, with unit top degree zero and degree fibre inequality for scalar matrices because A^I is preserved. At arity one, g(A)=1/2, g(B)=-1/2, g(top)=g(0)=0. Tilt by a=1, b=0, both Z_h=B. Then v(A)=1/2, v(B)=1/2, v(other line)=-1/2 and v(top)=1. Top maximizes at s=1/2 and zero maximizes at s+epsilon=3/2, epsilon=1. This is a valid single strict cut with w=1, mu=1. Set X=A, C(X,B)=0-(1/2)^2=-1/4. Quotient Q=M, r_j(X)=r(X)=1/2 and g_j(0,X)=v(A)-mu r(A)=0. The theorem gives 1/2+2(-1/4)=0<=0. Omitting covariance would assert 1/2<=0, false. This is a counterexample only to the altered formula, not to GLN's actual statement. The same trivial-site model also gives positive covariance 1/4 for X=Z=A. Thus rank axioms and the site action alone cannot prove purity.

## 9. Executed tests and limitations

`exact_tests.py` builds explicit F_2^2 base-group normalized-rank models on finite coordinate powers. It enumerates every subspace of dimensions <=4 (including non-coordinate subspaces), samples larger ambient spaces deterministically with seed 20261230, checks actual quotient cosets by minimum representatives rather than assuming rank subtraction, builds cuts by enumerating global maximizers, checks all adjacent tied maximizers, tests all five target identities/inequalities and unit endpoint bound, and exercises the ambient/conditioned rank and degree fibre fields on integer matrices with coefficients 0/1. It uses scalar integral divisors and a degree function equal to a weighted coordinate rank filtration plus the internal normalized degree 2[r(X intersect A^I)-r(A)r(X)]. The degree structure for this model follows from the rank fibre inequality for flags preserved by integral matrices, with rank equality for linear terms; shifts change filtration degree by c*r(X), scalar locality is trivial since disjoint nonnegative bounds force one bound to zero. In the model site actions and moves are trivial and covariance can be nonzero. The tests do not instantiate the actual GLN field families, uncountable support permutations, all integer matrices, general divisor lattices or actual Lean instances. No exactness/Err 0 assumption on ambient required for a valid supplied cut; some tested models have positive ambient unit degree for non-top subspaces, as intended.

The negative controls are not findings against the source: dropping positive slice width makes normalization undefined; dropping bottom maximality invalidates Err on the valid ambient degree g at A if fabricated cut top->bottom has epsilon=1/10; dropping supermodularity invalidates the per-piece inequality for merit r-r^2 and two distinct lines; dropping the covariance correction makes the actual valid cut fail as above. Run with `python3 exact_tests.py`; raw counts are in `test_run.txt`. Finite checks support but cannot substitute for the algebraic derivations.

## 10. Verdict and remaining work

All five statements reconstructed as consequences of the abstract hypotheses and quotient transfer; no circularity, sign error or normalization error identified. The key bridge used by the previously audited Conditioning.lean is now reconstructed conditionally rather than accepted as unexplained inequalities. This does NOT prove existence of the initial `Approx` satisfying the actual `Rules`, exact cut availability for the final model, or general slope purity or the classical Weil bound. The source-level graph includes auxiliary ultralimit/Harder-Narasimhan imports that are not necessarily declaration-level dependencies of these five statements; only kernel `#print axioms` and proof traversal establish the exact logical dependencies. The Lean diagnostic has not been run. Future: check `exists_kept`, `Final.pure` and `ProductSlopes.subDegree_le_of_near` on arbitrary non-coordinate abstract subobjects, then obtain actual Lean replay. The two con-ron external capacity declines remain no-verdicts. No remote benchmark result was assumed.
