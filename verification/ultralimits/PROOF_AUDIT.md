# U-001 / U-002 — Rank ultralimits, site actions and optimal degrees

Audit date: 2026-12-30. Source baseline: [2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474](https://github.com/constantterm/gln/tree/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474). This is a conditional mathematical reconstruction, not a certification of the complete project or an assertion of a new Weil bound. The source is Lean 4; no Lean executable was available on the audit machine. Finite tests independently use exact Python arithmetic. All assertions about infinite objects below are deductions from stated hypotheses, not empirical inferences.

## 1. Precise targets and logical boundary

* [Ultralimits/Sites.lean](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/Foundations/Ultralimits/Sites.lean), `GaussianFoundations.UltraOn.exists_sited`: given an ultrafilter U on I, Sited(L_i) for all i, a Families class P and P.HasSites, there exist K, Sited(K), and Lambda:UltraOn U P K with Lambda.Termwise.
* [ChargedBits/OptimalDegree.lean](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/Foundations/ChargedBits/OptimalDegree.lean), `GaussianFoundations.TestsBoundedBy.exists_best`: given Ranked(L_i), Deg(Div,L_i), Ranked(K), Lambda:UltraOn U P K, Unbounded(U), P.Closed(U), and for every epsilon>0, Err(L_i,epsilon) U-eventually, there exists Deg(Div,K) with Exact(K) and IsBest(Lambda).

Neither theorem assumes BSD, a Weil bound, a height-crossing inequality, nor the desired charged-bit tensor-degree result. Neither produces the input structures from arithmetic geometry. exists_sited does NOT need a nonprincipal ultrafilter or diagonal closure. exists_best does NOT need sites; completeness is a conclusion, not an assumption. A fixed divisor structure is shared by all degree inputs. In uses combining the results one must separately prove P.Closed and the error hypothesis.

## 2. Abstract foundations (what is assumed)

**Lin:** an additive commutative group M and distinguished additive subgroups of M^A for each finite coordinate set A, closed under top, intersection, direct image and inverse image under integer matrices f. In this notation a matrix acts by finite integer linear combinations. Zero, products, sums and kernels follow by closure. A Hom is a family of maps on these subobjects preserving intersection, image and preimage (not necessarily an element map M -> M'). A rank-preserving Hom is an Emb. This distinction is essential in the Henkin realization.

**Ranked:** r(top_Unit)=1; r(X intersection ker f)+r(fX)=r(X); rank is strictly increasing under strict inclusion. Using the zero matrix and coordinate projections yields r(0)=0, 0<=r(X)<=|A| and product additivity. Apply rank-nullity to (x,y)->x+y on X x Y, whose kernel is isomorphic to X intersection Y by x->(x,-x), giving

    r(X+Y)+r(X intersection Y)=r(X)+r(Y).
    e(X,Y)=r(X)-r(X intersection Y)
    d(X,Y)=e(X,Y)+e(Y,X)=r(X+Y)-r(X intersection Y).

Triangle inequality follows from modularity and monotonicity: r(X intersection Y)+r(Y intersection Z)<=r(Y)+r(X intersection Z). Strict rank makes d a metric. Excess is contractive under both f and f^-1: for images, apply rank-nullity to X and X intersection Y, use monotonicity of the kernel parts and f(X intersection Y) subset fX intersection fY; for preimages use r(f^-1X)=r(ker f)+r(X intersection f(top)) and the intersection contraction below.

**Sited:** Site = real numbers as a set; an action of its full permutation group via Emb, respecting identity and composition; every subobject X has some countable support. On(S,X) means there exists countable T subset S such that every permutation fixing T pointwise fixes X. No topology of the real numbers is used. Tensor extends Sited by rank multiplication for disjointly supported objects; not required for exists_sited.

**Divisors:** a real submodule of functions P -> R closed under pointwise supremum, hence infimum, with a nonnegative-on-positive-elements real linear degree. Mat.Integral(f,D,E) means: for each output k and integer tuple x, if x_i=0 whenever D_i<=E_k then (fx)_k=0. Equivalently every nonzero matrix coefficient f_ki requires D_i<=E_k (test the i-th basis vector; converse by summation). We use only reflexive/pull/zero/constant and monotone identity cases proved in the divisor and matrix foundations. Deg uses a Class Bd of subobjects (top, intersection, image, preimage closed); a real function g_D(X), zero on bottom at every divisor and zero on unit top at D=0. On Bd:
 
    g_D(X)+g_E(Z) <= g_D(X intersection f^-1 Z)+g_E(fX+Z)  (f integral)
    g_(D+E constant)(X)=g_D(X)+r(X)*degree(E)
    g_(F+D+E)(X)+g_F(X)=g_(F+D)(X)+g_(F+E)(X)

in the last identity D,E have disjoint absolute-value bounds in the divisor lattice. Err(epsilon): g_0(X)<=epsilon*r(X) for all Bd X. Exact extends Complete and Err(0), and each {X: Bd X and c<=g_0(X)} is closed. Degrees (height/volume structure elsewhere) is NOT the same class as TestsBoundedBy.Deg.

**Set-theoretic/proof-theoretic footing:** ordinary classical arithmetic, additive group closure, finite integer linear algebra, real completeness/compactness, existence/use of supplied ultrafilters, and classical choice (coordinate lifts, selecting representative sequences, choosing witnesses). These are conceptual dependencies, not an asserted Lean axiom list. Imported Mathlib and actual kernel axiom closure must still be checked using AuditUltralimits.lean. Input class fields are mathematical assumptions, not Lean global axioms.

## 3. Construction of the rank ultralimit

Source: Product.lean, Completeness.lean (Ultra.exists), Quotient.lean, Henkin.lean, Basic.lean, Defs.lean (all in Ultralimits).

Let M=product M_i, whose distinguished subgroups are exactly rectangles X=product X_i under M^A = product M_i^A. An inclusion of rectangles implies coordinatewise inclusion by filling other coordinates with zero. Image commutes with products by choosing a preimage in each coordinate, and preimage and meet commute immediately. Thus rectangles are a Lin and recover each X_i uniquely.

Set R(X)=lim_U r_i(X_i). Each term lies in [0,|A|]; compactness gives a finite real ultralimit and Hausdorffness makes it unique. Rank-nullity, normalization, monotonicity and modularity pass to the limit. R need not be strictly increasing: for normalized rank on F2^n, a line has rank 1/n -> 0, even though the rectangle of lines is not zero. An ordinary elementwise ultraproduct does not solve this problem.

Define X <=_0 Y iff R(X)<=R(X intersection Y); by monotonicity this means equality. Write X~Y iff both directions hold, equivalently d_R(X,Y)=0. For any Z modularity proves

    0 <= R(X intersection Z)-R(X intersection Y intersection Z)
       <= R(X)-R(X intersection Y).

Thus intersecting preserves null excess. Transitivity: if X<=_0 Y and Y<=_0 Z, then R(X)=R(X intersection Y)=R(X intersection Y intersection Z)<=R(X intersection Z)<=R(X). If X<=_0 Y and X<=_0 Z the same intersection inequality gives X<=_0 Y intersection Z. Image contraction and preimage contraction were derived above and work with R without strictness. Thus Null axioms (actual containment, transitivity, meet, map, comap) all hold. A mere quotient of the subobject lattice is insufficient: Lin needs actual subgroups of powers of a common additive group.

## 4. Henkin realization (Null.exists_quotient)

This is the foundational nontrivial step, not an appeal to an unproved representation theorem. Read Henkin.lean: Node, exists_type, Holds.of_insert, Closed.conservative, Proves.witness, exists_generic, Null.exists_quotient.

A node v has a natural level, a finite list of previously named variable arguments, and a finite tuple of own variables, with constraint X_v on their concatenation. Terms are finitely supported integer combinations of variables (v,k); a valuation omega assigns elements of original M to each variable. For finite node set S, Sat(S,omega) means all these constraints hold. For a finite tuple t of terms its exact type T_S(t) is the set of evaluations with Sat(S,omega). It is a distinguished subgroup: for empty S, t uses finitely many variables so it is a matrix image of top. To add a node, first take the type of (args(v),own(v),t), intersect with the inverse image of X_v under projection to its constraint coordinates, then project onto t. This proves existence of the type using only Lin closure.

Holds(S,t,Y) means there exists a distinguished subgroup Z with T_S(t) subset Z and Z<=_0 Y; equivalently T_S(t)<=_0 Y. Closed(S) requires each node's argument level be strictly lower, and its arguments be provably in the projection of its constraint using only strictly lower-level nodes of S. Proves(t,Y) means Holds for some finite closed S. Closed sets are closed under union; proofs can be enlarged to such a union. Provability is monotone under <=_0, closed under intersections, and respects inverse images (evaluation commutes with matrices). Proved tuples in Y form an additive subgroup: combine finite closed witnesses, use additivity of constraint subgroups and compatibility of <=_0 with sums. Coordinatewise provable zero is equivalent to tuple provable zero since bottom is the intersection of coordinate zero constraints.

**Conservative elimination:** fix a root r without arguments. Suppose a closed S together with r proves that r.own lies in Y. Remove a non-root v of maximal level. No remaining node can reference v (strict lower argument levels); root has no arguments. Its existence requirement says that the type P of (v.args,r.own) over the remaining S satisfies P<=_0 pi_1^-1(pi_1 X_v). Indeed its first projection is contained up to null excess in pi_1 X_v, and pullback/meet preserve <=_0. Intersect P with this preimage; it is null-equivalent to P. Every point of that intersection extends to an assignment of v's own variables by a witness to membership in pi_1 X_v. All other node constraints and root output remain unchanged; the extended assignment lies in the original finite diagram. Hence the second projection of the intersection is contained in a subgroup W<=_0 Y that witnessed the original proof. Map compatibility then implies pi_2 P<=_0 Y. Remove v without changing the provability of the root. Induction on the finite set, always eliminating maximal level, leaves only r. If r appears in S it need not be removed; when selected by induction, the already inserted root remains. This is the source's Holds.of_insert and Closed.conservative. No infinite diagram satisfaction is asserted; null feasibility suffices for eliminating fresh variables.

**Generic separation:** for any X take a root r with no arguments and its own tuple constrained to X (up to finite reindexing). The tuple t=r.own proves X. If it proves Y, conservativity reduces to {r}. Every x in X is an evaluation of r.own satisfying that single constraint (assign other variables zero). Thus X<=_0 Y. This separates all non-null inclusions without assuming M already has generic points.

**Image witness:** if t proves fX, choose the finitely many variables e supporting t, with matrix g such that t=g(e). Add a node v of higher level than all old nodes and argument variables, with constraint

    R={(a,b): b in X, f(b)=g(a)}.

It is a distinguished subgroup by intersection and preimage of the kernel of f*pi_b-g*pi_a. Its first projection is g^-1(fX). Old proof implies the new arguments are provably in that projection, so the expanded diagram is closed. The new tuple s=v.own proves X and f(s)-t proves bottom. This existential step uses only finite diagrams and finite matrix closure.

Let T be the free abelian term group and J the subgroup of provably zero scalar terms. M'=T/J, pi:T->M' the quotient. Define F(X)={pi(t): Proves(t,X)} in (M')^A. This is well-defined: two tuples with equal quotient coordinates differ by a provably zero tuple, and subgroup closure gives membership invariance. Intersections are preserved by combining proofs; preimages are preserved by the matrix evaluation identity; direct images are preserved in both directions, with the witness lemma proving the hard direction. F(top) is all of (M')^A. Give M' exactly the distinguished subgroups F(X). This produces Lin and a surjective Hom F on subobjects. Generic separation and monotonicity yield

    F(X) subset F(Y) iff X <=_0 Y.

Hence F identifies exactly null-equivalent rectangles. Rank on F(X) is R(X), well-defined by the two containment tests. Strictness follows because equality of rank on a proper inclusion would force opposite null containment, hence equality. Normalization and exactness descend using preservation of kernels, image and meet. This completes the independent mathematical reconstruction of Prerank.exists_quotient, including realization rather than merely a lattice quotient. It uses no sites or degrees.

## 5. Restriction and site action (U-001)

Define Lambda(X)=F(product X_i); surjectivity, meet/map/comap and rank convergence hold. Restrict allowed subobjects to the image of P; Basic.Class.lin retains the same underlying carrier, changes the admissible subgroups, inherits rank and closure. For P X, rank convergence and all operations remain valid (outside P the function has no relevant constraint). Thus UltraOn.exists holds.

HasSites means P is stable under every site permutation and every P-family admits a common countable S on which each term is supported. For g define

    g_K(Lambda(X))=Lambda((g_i X_i)_i).

If Lambda(X)=Lambda(Z), lim_U d_i(X_i,Z_i)=0. Each g_i is an isometry since it preserves rank, meet and sum. Therefore lim_U d_i(g_i X_i,g_i Z_i)=0, and the definition is independent of representative. It preserves meet/map/comap and rank by coordinatewise operations and ultralimit laws. Inverse is induced by g^-1. Identity and multiplication follow on every subobject by surjectivity. Each Y=Lambda(X) has a common countable support S: every g fixing S fixes all X_i and therefore Y. This establishes Sited(K) and Termwise, as claimed.

Supported families satisfy HasSites and Families.Closed: a countable sequence of such families has a countable union of common supports; any diagonal family lies on this union, whether or not it is metrically near. For countable I even all families have common countable supports. For arbitrary I this cannot be inferred from pointwise countability alone.

Downstream (not needed for U-001): On.inter uses the full permutation group on an uncountable set. For countable supports A,B and g fixing A intersection B, partial bijections of countable sets extend to permutations by bijecting their complements, which retain the same uncountable cardinality. Explicitly: if X fixed by Stab(A),Stab(B), select h in Stab(B) such that h(A\B) avoids B union g(A) union A. Then h(A) is also a support; select k in Stab(h(A)) with k|A=g|A (possible as A and g(A) meet h(A) only in A intersection B, and g fixes these points). Since k fixes X and agrees with g on A, g fixes X.  For arbitrary S,T reduce to countable subsets. In on_lim use common T and On.inter for U-eventually supported terms, so the limit has support S intersection T. Moving supports apart in SiteAction uses the same fresh-site extension property; Tensor rank identity then descends by rank convergence **only if the coordinate structures already are Tensor**. None of these later facts is needed to prove exists_sited itself.

## 6. Slow diagonal, completeness and reachable-degree closure (U-002)

Unbounded(U) means there exists N:I->N with N(i)->infinity along U. For each fixed j suppose p_j(i) is U-eventually true. Set k(i)=largest k<=N(i) such that every p_j(i) for j<=k holds, defaulting to zero if none. For fixed m, the finite intersection of p_0 through p_m with N>=m is U-large, hence k>=m U-eventually. On p_0, all tests through k(i) hold. No countable intersection of U-large sets is claimed. This is exists_slow.

P.Closed is a diagonal closure hypothesis, not topological closedness of an ordinary set: for X^n all in P, if W_i=X^{k(i)}_i is U-eventually within any epsilon>0 of some fixed X^n_i, then W belongs to P. For a controlled Cauchy sequence Y_n in K, pass to a subsequence with d(Y_k,Y_n)<1/(n+1) for all k>=n (standard Cauchy subsequence argument). Choose P-representatives X^n. Use p_k(i): for all n<=k, d_i(X^k_i,X^n_i)<=1/(n+1), U-large by distance convergence and strict slack. The slow diagonal W is within 1/(n+1) of X^n U-eventually, so P.Closed gives W in P and distance convergence gives d(Lambda W,Y_n)<=1/(n+1). Every Cauchy sequence therefore converges. No completeness of component ranks was assumed.

Define Reaches(Y,c) iff there exists X in P, all X_i in Bd_i, Lambda X=Y, and for every d<c, d<g^i_0(X_i) U-eventually. This is finite-real lower-limit reachability; not the assertion that g_0 has a finite limit. In particular g_0 -> -infinity gives no reachable c through that family.

To prove the reachable subset of K.Sub(A) x R closed, let (Y_n,c_n)->(Y,c) with reachable witnesses X^n. For fixed k impose:
 
    g^i_0(X^k_i)>c_k-1/(k+1),
    d_i(X^k_i,X^n_i)<d(Y_k,Y_n)+1/(k+1), for n<=k.

Both conditions are U-eventual (finite many n). Slow diagonal yields W_i=X^{k(i)}_i, k(i)->infinity; each W_i is Bd_i, including exceptional indices. For fixed n, any epsilon>d(Y,Y_n) eventually bounds d_i(W_i,X^n_i), because d(Y_k,Y_n)+1/(k+1)->d(Y,Y_n). Choosing n close enough gives P.Closed, then d(Lambda W,Y_n)<=d(Y,Y_n) by taking epsilon down to the limit. Consequently Lambda W=Y by triangle inequality and n->infinity. Also c_{k(i)}-1/(k(i)+1)->c, so every d<c is eventually below g_0(W_i). Thus Reaches(Y,c). Metric sequential closedness gives actual closedness.

## 7. Lipschitz increments from degree axioms

For D<=D' coordinatewise, X<=Y in Bd, use fibre with integral identity, input Y at D and X at D': intersection is X, sum is Y, yielding

    g_D'(X)-g_D(X)<=g_D'(Y)-g_D(Y).

Choose a nonnegative divisor V dominating all |D_a| (finite join); let s=degree(V)>=0, the source spread D. Put v_D(X)=g_D(X)-g_0(X). For X<=Y the preceding inequality applied to -V<=D<=V and the constant-shift axiom give

    -s*(r(Y)-r(X)) <= v_D(Y)-v_D(X) <= s*(r(Y)-r(X)).

For incomparable X,Y apply the comparable estimate to X intersection Y and both X,Y, add; by modularity

    |v_D(X)-v_D(Y)| <= s*d(X,Y),   |v_D(X)|<=s*r(X)<=s*|A|.

No Lipschitz continuity of g_0 is assumed. Err(e) gives g_D(X)<= (s+e)r(X). The unit normalization and fibre yield zero degree of every top at D=0: for products, include each factor with the other zero to get the lower inequality by supermodularity; apply fibre to projection and bottom to get the reverse. The factors' degrees reduce to the unit via reindexing and iteration. This is degree_prod_sumElim, degree_pi_eq_sum, degree_top_eq_sum in NearlyNonpositiveDegrees.lean. The bottom normalization is input.

## 8. Optimal envelope, all divisors simultaneously

Let R_Y={c:Reaches(Y,c)}. It is downward closed and closed by section 6. For any c>0 choose epsilon>0 with epsilon*|A|<c and d strictly between epsilon*|A| and c. Error hypothesis and reachability are both U-eventual and contradict one another at an index in their intersection. (When |A|=0, epsilon=1 works.) Thus R_Y subset (-infinity,0]. Define Bd_K(Y) iff R_Y nonempty. For such Y, c*=sup R_Y is finite and belongs to R_Y by real completeness and closedness; choose a representative X witnessing this greatest element. By reachability, for each d<c*, g_0(X_i)>d eventually. If for some d>c* the inequality g_0(X_i)<d is not eventual, the ultrafilter complement gives g_0(X_i)>=d eventually; then X reaches d, contradiction. Hence g_0(X_i)->c*.

For every divisor tuple D the bounded increments v_D(X_i) have a unique finite ultralimit v_D(Y) by compactness. For any other admissible representative Z of Y, the bound |v_D(X_i)-v_D(Z_i)|<=s*d_i(X_i,Z_i)->0 ensures the same increment limit. Define g^K_D(Y)=c*+v_D(Y), and arbitrary zero off Bd_K. This optimum uses ONE X for ALL D. No uncountable diagonal or exchange of supremum and limits is used. All D individually have limits along the original U because increments are uniformly bounded. We have IsBest.best.

For IsBest.le, suppose an admissible X represents Y and u_i->c, u_i<=g_D(X_i) eventually. Since |v_D(X_i)|<=s*|A|, X reaches c-s*|A|, so Y in Bd_K. Now compare X to its optimum representative Z. Their increments have same limit v_D(Y). For any d<c-v_D(Y), eventually u_i-v_D(X_i)>d, hence g_0(X_i)>d. Thus c-v_D(Y) in R_Y, giving c<=c*+v_D(Y)=g_D^K(Y). This also verifies the source's more general comparison with a different limit point using the Lipschitz distance term.

## 9. Degree axioms and Exact on the limit

For Bd_K X,Z choose best families X_i,Z_i. For integral f and D,E set

    A_i=X_i intersection f^-1 Z_i, B_i=f X_i+Z_i,
    x_i=g_D(X_i), z_i=g_E(Z_i), a_i=g_D(A_i), b_i=g_E(B_i).
    a_i+b_i>=x_i+z_i.

Both A_i and B_i in their classes by closure. Write x=lim x_i, z=lim z_i. Eventually Err(1) gives a_i<=Amax=(spread D+1)|A| and b_i<=Bmax=(spread E+1)|B|, while x_i+z_i>x+z-1. Therefore a_i>=x+z-1-Bmax; compactness gives a finite ultralimit a. IsBest.le on A_i with u_i=a_i and B_i with u_i=x_i+z_i-a_i yields

    g_D^K(X intersection f^-1 Z)>=a,
    g_E^K(fX+Z)>=x+z-a,

and both limit subobjects belong to Bd_K. Add: fibre inequality. No assumption that the best families remain best under f is needed. Taking f=id gives intersection closure; taking Z=bottom gives image closure; taking X=top gives preimage closure. Constant top and bottom reps belong and reach zero; since every reachable c<=0, their g_0 is zero. Bottom's every increment is zero by rank convergence and the bound |v_D|<=s*r, so bottom degree vanishes all D. This also gives unit normalization.

Constant divisor shift and local inclusion-exclusion hold for the same best representative, and sums, products with fixed scalars, and ranks pass through unique finite real limits. This verifies all Deg fields. Exact: completeness proved in section 6, g_0<=0 by section 8, and {Y:Bd_K Y, c<=g_0(Y)}={Y:Reaches(Y,c)} closed by pulling back closed Reaches through Y->(Y,c). IsBest was proved above. This completes U-002 conditional on the exact source hypotheses.

## 10. Gap search and falsification strategy

| Attack | What would fail | Result |
|---|---|---|
| Equate all rank-null rectangles with literal zero in original carrier | Ordinary pointwise equality does not coincide with normalized rank | Real counterexample of lines in growing F2^n; source uses Henkin realization instead |
| Henkin witness circularity | A new witness could alter assumptions that justify it | Strict node levels, finite supports and maximal-level elimination avoid that; source and reconstruction agree |
| Site action ambiguity | Different reps could induce different images | Rank isometry gives well-defined descents |
| No common support | Pointwise countable supports need not have countable union over arbitrary I | HasSites explicitly supplies common support; supported class enforces it |
| Finite support intersection | Pointwise stabilizers need not generate intersection stabilizer on finite Site | Two-point negative control; actual Site is uncountable, fresh-site proof applies |
| Diagonal uses countable filter intersection | Not true for nonprincipal ultrafilter on N | Slow index requires only finite intersections; cofinite numerical simulation |
| Supremum not attained | Arbitrary nonclosed achievable set can be (-infinity,0) | Closed_reaches gives attainment; unboundedness + diagonal closure necessary to this proof |
| Base degree optimizer fails for D != 0 | Arbitrary increments differ on equivalent reps | Negative control; degree increment Lipschitz derived from axioms |
| Degree goes to -infinity | No finite witness, possible non-admissible limit | Reachability explicitly excludes it; no fictitious finite lower bound |
| Fibre terms cancel +infinity and -infinity | Cannot pass their individual limits | Err(1) and spread bound each above; sum bounds them below |
| Restricting to P does not yield all subobjects | Image class may be proper | Class.lin restricts distinguished subobjects; surjectivity is onto that class only |
| Hidden circularity with tensor-degree existence | Would invalidate downstream application | Both targets independent of tensor-degree conclusion; every coordinate hypothesis remains to be established |

**Verdict:** conditional math reconstructed including the quotient realization, diagonal closure, exact upper envelope and fibre transfer. No decisive mathematical gap found in these two abstract arguments under their stated hypotheses. This is not a proof that the upstream application instantiates every hypothesis or that all Lean declarations have only standard axioms. The finite tests cannot check infinite ultrafilter existence, arbitrary group structures, full Henkin diagrams, or every divisor lattice; a concrete finite generic separation test checks the intended quotient order, not the general syntactic realization. A declaration-level kernel replay and upstream instance audit are outstanding. The import graph is a syntactic local-module closure, not a kernel dependency/axiom list. See raw test_run.txt, exact_tests.py, dependency_graph.json, and AuditUltralimits.lean.

## 11. Executed tests and source closure

The exact test output is in test_run.txt: 15,625 rank/null pairs, 250,000 matrix-map/preimage pairs, 1,562,500 site-action pairs, 15,625 finite generic separation pairs, 10,000 slow-diagonal indices, 78,125 envelope cases, 10,000 fibre arithmetic cases, six negative controls. henkin_test_run.txt independently tests finite existential elimination and image witnesses: the first test enumerates all pairs of two-component binary relations (second component invisible), and verifies root projection survives when the argument projection is null-feasible; infeasible inputs demonstrate loss of root values. The two target import closures contain respectively 15 local modules (2,086 lines) and 18 (2,543 lines), plus Mathlib. No explicit line-initial axiom/sorry/admit candidates were found by the limited textual scan; this is not an axiom audit. The pinned target blobs were re-fetched and matched the cached source exactly: Sites.lean 8456f2f46ff21237142bf4f11755d7d7eb027b8c; ChargedBits/OptimalDegree.lean b1a9516f34740dccde36503a8cb441c35a62f101.
