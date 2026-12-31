# FirstChargedBitModelsExist, Seed.claim and Cube — existence audit

Date 2026-12-30. Upstream constantterm/gln at 2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474. This is a source-level investigation, independent algebraic reconstruction of the main chain, and exact finite checks. It is **not** a line-by-line independent proof of the 183-module closure, nor a Lean or con-ron replay. We do not assert that the generalized Weil bound has been independently proved.

## 1. Evidence and scope

The closure of PlanarCrossing/Main, Cube/Main and ChargedBits/InitialAction contains 183 local modules and 28,386 lines excluding trailing blanks, external boundary Mathlib. All 183 files were retrieved at the pinned commit; import statements match the previously collected import graph. source_manifest.json records blob hashes. DECLARATION_LEDGER.md records lexical declaration locations for navigation, not elaborated dependency or axiom lists. No line-leading literal axiom/sorry/admit or sorryAx/admit token was found in the lexical scan; this is not a kernel axiom certificate. Earlier conditional audits are not treated as proofs of existence.

Primary declarations:
- [FirstWorld and FirstChargedBitModelsExist](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/Foundations/ChargedBits/InitialAction.lean), lines 12–38.
- [Seed.claim](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/Foundations/PlanarCrossing/Main.lean).
- [Cube.initialChargedBitModelsExist_of_seedClaim](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/Foundations/Cube/Main.lean).
- [Assembly/RiemannHypothesis.lean](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/Foundations/Assembly/RiemannHypothesis.lean): installs the typeclass instance using Seed.claim. FirstChargedBitModelsExist is a proposition, not itself a theorem of existence; the Cube implication is conditional on Seed.Claim; assembly supplies a separately proved claim.

Logical chain:
    Seed.claim (not CrossingBuilt)
       → Cost.not_affords → swapArrayLowerBound_of_claim
       → exists_sizes → nonempty_complexityMeasureFamily
       → rank envelopes → compact zero-scale volumes
       → HasVolumes, uniform C and D>0
       → lattice cube / common midpoint → finite rank quotient layers
       → finite Fibre, length and height → Stage
       → finite-site/place directed limit → FirstWorld
       → FirstChargedBitModelsExist
No downstream charged-bit purity assumption occurs in the source import closure of Cube/Main (only the ChargedBits initial interface and its definition imports). Distinguish this from the actual declaration dependency graph which requires kernel diagnostics.

## 2. Exact meaning of Seed.Claim

Let N=2^k and X(i,j,l,m)=1 if i=l and j=m, else 0. Define Near(ε,F,v) by existence of a real linear combination u of integer tensors in the finite family F such that max_i |v_i−u_i|≤ε. Define nearSpan over Q as the rational linear span of **all integer vectors** Z satisfying Near(ε,F,Z). It is not the ε-neighborhood itself and not simply span(F).

A square tensor is the contraction
  F(x0,x1,x2,x3)=Σ_{i,j,k,l,p,q} A(x0,l,i,p) B(x1,i,j,q) C(x2,j,k,p) D(x3,k,l,q)
with Boolean factors. Indices have sizes ab,bc,cd,da,ac,bd, respectively. Thin means there exists θ∈[0,1] with ab,cd≤2^{(θ+δ)k}; bc,da≤2^{(1−θ+δ)k}; ac,bd≤2^{δk}. CrossingBuilt means:
  for every δ>0 and every real C, for all sufficiently large natural k,
  there exists a finite F of at most 2^{δk} thin tensors such that
  X∈nearSpan_Q(2^{−Ck},F).
Claim is its negation. Negating the quantifiers yields existence of δ>0 and C for which arbitrarily large k fail; not failure for every k, nor an explicit numerical uniform exponent in the source.

### 2.1 Ordinary matrix flattening is not a proof of Seed.claim

Flatten X across (0,1)|(2,3) or (1,2)|(3,0): a permutation of an N²×N² identity matrix. Rank X=N². For a square tensor, either adjacent cut is a sum of at most bc·da·ac·bd or ab·cd·ac·bd rank-one outer products (sum away the noncrossing internal indices). Therefore one of the two cut ranks is at most 2^{(1+4δ)k} (take whichever of θ,1−θ is ≤1/2). The minimizing cut can vary by tensor, so even a naive sum of minimum ranks is not a bound on either common flattening. More importantly, nearSpan is larger than the original span. Example F={(M,1)} with integer M≥2; (1,0) is distance ≤1/M from (1/M)F. Then nearSpan contains F and (1,0), hence all Q². A rank bound only on members of F is insufficient. This is a concrete negative control against an attractive but invalid shortcut, not a counterexample to Seed.claim.

### 2.2 Approximate span algebra (PlanarCrossing/ApproximateSpans)
For errors ε,ε', triangle inequality gives addition; multiplying by real t costs |t|ε. For an integer Z near F, fractional part of μ gives a rounding witness Z_μ=floor(μ)Z, so μZ−Z_μ is still near within ε. For a real vector in nearSpan, choose an independent spanning subset of integer near vectors (at most ambient dimension d) to obtain Rounds(d ε,F,v). Conversely for integer T satisfying Rounds(ε,F,T), choose dyadic witnesses Z_j near 2^{-j}T. Their errors imply
  Z_j−2Z_{j+1} is within 3ε of span(F),
  T−2^j Z_j = Σ_{l=0}^{j−1} 2^l(Z_l−2Z_{l+1}) + T−Z_0.
The base T−Z_0 has error ε. For sufficiently large j, 2^{-j}T is itself within ε of 0, so take Z_j=0. This proves membership in nearSpan(3ε,F); rational inputs follow by clearing denominators (Rounds is invariant under rescaling its vector argument because it quantifies all μ).
Small-generator lemma: write Z=Σ c_i F_i+e with |e|≤ε, replace by Y=Z−Σ floor(c_i)F_i. Then |Y|≤ε+#F max|F_i| and the removal is an integer combination of F_i. This makes the generating search finite (not necessarily computationally feasible). For tensor products expand YZ−uv=(Y−u)Z+(Z−v)Y−(Y−u)(Z−v). The small-generator bounds imply ε #G m'+ε' #F m+3εε'. For an integer linear map, error is amplified by its maximum row l1 norm; a coordinate restriction does not amplify it. These are elementary algebraic lemmas, independent of CrossingBuilt.

## 3. Seed.claim: compression and diagonal contradiction

Seed.claim uses Round.claim_of in Compression/Diagonal:58ff with the following separately constructed interfaces. The proof is a contradiction of CrossingBuilt, not a direct rank bound. The 78 PlanarCrossing files (12,551 lines) are indexed; only the main algebraic transformations and interfaces are independently reconstructed here. Full correctness of each graph enumeration, planar certificate, routing, compression and universal machine is still an audit obligation.

### 3.1 Dependency interfaces and audit obligations
- Trees/CrossingHypothesis.uncross transforms approximate crossing synthesis into thin-cycle combinations modulo an arbitrary positive integer q≤2^{Dk}. Source fixes δ=1/(14(t+1)), accuracy exponent D+4, and uses integer nearSpan/rounding; must validate simultaneous modulus bounds and coefficient growth. Trees/Moves, NetworksOnWirings, PatchesWiringsGrids and PlanarNetworks propagate the uncrossing moves and expand bounded-size constraint networks.
- Trees/Main.treesClaim: under CrossingBuilt, every bounded-degree finite patch of size ≤Q is representable by signed weighted plane terms with controlled term count, size, exponent and integer digit sums. Key algebra: for length L choose Y_0=T, Y_L=0 and residues H_j=2^{L−j}T−2^L Y_j from the small representability hypothesis. Digits Z_j=Y_j−2Y_{j+1} telescope to T=Σ2^j Z_j and 2^L Z_j=2H_{j+1}−H_j. Each scaled digit is a sum of at most 3s signed terms. This uses only the additive group. Existence of small H_j is the hard part furnished by uncrossing; not proved by this identity.
- PlanarityCertificate/Main.labelledPlaneGraphStatement_holds builds a finite labelling system for bounded discs: degree ≤3, bounded labels, every paired closed compatible labelled object is a disc with prescribed boundary, and each original disc has unique labels on vertices. Audit soundness/completeness and boundary multiplicities, not just Euler characteristic.
- Division/Main.divisionClaim and piecesClaim partition networks into connected bounded pieces with a cut-length inequality and uniqueness. Cut/Main.cutClaim joins these labelling and division certificates and contracts pieces into a patch box. Algebraically the sum over assignments is preserved by grouping configurations; unique labelling/partition prevents extra multiplicities. Validate existence and uniqueness for every multiset network.
- Drawing/Contraction.contract and Drawing/Main.draw replace contracted patches and plane terms by drawn trivalent diagrams, preserving value and counters; need verify ports, planarity, and the tag multiplicity bound.
- Compression/InductionStep.roundClaim combines TreesClaim, CutClaim and DrawClaim. Given a counted tile set P with a size budget gV and complexity parameters h,w,r,n, yields P' with size V, controlled fit and Agree(2^{-n},P',P) modulo integers. Compression/Main.compress repeats this via ρ=floor(t/c), bounding growth by 2^{cρ}≤2^t and accumulated error by ρ2^{-t}≤1/10 for sufficiently large t. No circular use of the eventual Seed.claim: CrossingBuilt is the temporary contradiction hypothesis.
- Circuit/Main.machineClaim (dependent on Draw.draw), SortingNetworks/Main.sortClaim, Packing/Main.packClaim implement system-value computation and packed routing under explicit fit/size bounds. Source uses finite circuits, sorting and state transitions, not a general undecidability principle. They need independent per-machine audit (including encodings and arithmetic bounds).
- Surface/Main.surfaceClaim, Division/Main.piecesClaim → RibbonCutting/Main.narrow; UniversalSystem/Main.universalClaim supplies a universal system and a diagonal input whose value agrees with the represented tile set. These universality and narrowing properties are essential, not consequences of the final half-integer contradiction.

### 3.2 Diagonal proof, exact arithmetic
Definition Agree(ε,a,b) means ∃ integer z with |a−b−z|≤ε. Agreement composes by adding the witnesses and errors.
Round.exists_small_agreeing_with_system uses packing, sorting, circuit representation then compression (1/10) and prior error, yielding
  Agree(1/5,P.value(x),S.value(x)+half/2)
for every small input x; P's fit and size are bounded by powers of h and n. The program first selects universal bound C, narrowing constants B,K, then K', compilation constants A₁,A₂≥1, then a single sufficiently large t in all five eventual sets. Put h=16^t=2^{4t}. The nested fit cost is A₁A₂ 2^{3t} ≤ 16^t since t≥A₁A₂ and t<2^t. No reversed quantifier choice (t before constants) is used.
Construct U universal system, P₁ compiling U with half=true, S narrowing P₁, P₂ compiling S with half=false. Universal diagonal witness x satisfies U.Small x and U.value x=P₂.value x. Narrowing gives S.Small x and S.value x=P₁.value x. Abbreviate a=P₁.value x and b=P₂.value x. Then
  |a−b−1/2−z|≤1/5,
  |b−a−z'|≤1/5.
Add:
  |−1/2−(z+z')|≤2/5.
Hence −9/10≤z+z'≤−1/10, impossible for an integer. Source writes z+z'<0 and 0<z+z'+1 then omega. The strict 2/5<1/2 is vital: two 1/4 errors can attain a half-integer separation (a=1/4,b=0). Tests exhaust rational twentieths for the pair and explicitly demonstrate this boundary. This proves Claim **provided** the packing/sorting/circuit, universal, narrow and compression interfaces actually satisfy all their stated hypotheses. No assumption of the desired crossing obstruction is required at the contradiction step.

## 4. From Seed to complexity measures (CostComplexityMeasures)

MainTheorem.not_affords: Seed.Claim implies a positive γ such that crossing wire product bitWire(0,2)·bitWire(1,3) is not afforded under thin tariff at price 1+γ. Contrapositive: hypothetical arbitrarily cheap crossing at γ=δ/2 yields a block of m bits, use j=floor(k/m)+1 blocks, so k≤mj≤k+m and j≤2k for k≥1. Thin squares at the repeated block scale remain within δ slack for large k. Spans.trans, dual Bohr transference and polynomial factor absorbed by exponential slack give ≤2^{δk} generators with nearSpan accuracy 2^{-Ck}; contradiction. Source explicitly increases precision constants by max(16,2^C), accounting for ambient 2^{4k} coordinates. A full independent quantitative proof of dual Bohr transference and array calculus remains open in this audit.

SupportingFunctionalsPrice/Main.exists_rows constructs additive monotone price p via a tariff average over n cuts. For d(a,i;b,j)=p(bitWire((a,i),(b,j))), put A_i=d(0,0;0,i)+d(0,i;0,n), B_j analogous on row 1. Inequalities: crossed ends ≥1+γ, straight ends ≤1, A_i+B_j≤1, and neighboring within-row wires ≤1/n. Triangle inequality on the two crossed routes gives each across-row d(0,i;1,j)≥γ/2. In fact 1+γ≤A_i+B_j+2d≤1+2d. Source derives swapArrayLowerBound γ^3 log 2/72>0; this latter array-count lower estimate and existence of p via affordability separation remain source-level dependencies.

Cost.Main.nonempty_complexityMeasureFamily invokes exists_sizes with the positive swap lower bound, freeMerging and batches_holds. Sizes.cost is a limiting complexity measure whose certificate includes nonnegativity, matrix left/right monotonicity, upper triangular lower bound, block subadditivity, unit lower bound, shift scaling exp(−e), copies with shift log r, product mean inequality, scale comparison, equality for matching normalized site counts, upper exponential bound and strict lower >1 on some gate row. This is not merely ordinary matrix rank. Verify all 34 cost modules' arithmetic register construction before treating this supply as independently established. In particular lower>1 is the bridge to a nonzero model; replacing it with ≥1 would allow D=0.

## 5. Cube volumes: restoring a linearized geometric scale

For finite s, state space=(s→Bool)^2. swap_Z interchanges the two copies at indices Z; loc(g,h) acts independently. Gam is generated by these operations. For coefficient ring A, Lam=A[Gam × (R,+)], formal shift(e)=term(1,id,e). Multiplying shifts adds exponents. mergeRow(Z,a)=[1, term(1,swap_Z,a)]. All such rows Full: right inverse with first entry 1, second 0. The full-matrix condition elsewhere requires a right inverse with localized entries, not merely ordinary numerical full row rank.

### 5.1 Supporting ranks
Volumes/MaximumOfRanks.exists_isRank obtains an additive functional supporting the complexity at each chosen matrix. Matrix classes modulo finite row/column reindexing form an additive monoid under block diagonal. Complexity C(a+b)≤C(a)+C(b); using copies with shift log n and exp shift rule yields C(n a)=nC(a) for n>0; C(0)=0 follows from C(0)=2C(0). The additive separation theorem in ConvexDuality provides r≤C with equality at a prescribed a. Translation-rule monotonicity preserves left/right and triangular inequalities under arbitrary extra blocks. Unit normalization 1 and nonnegativity follow from C.one, C.unit and monotone block inclusion. Exact homogeneity of shifts follows from monotonicity and log n copies; logs of positive rationals are dense. This supplies IsRank, not assumed rank of an existing model.

### 5.2 Tangent limit
Let τ_j=2^{-j}. For Full matrix m with u rows,
  zoom_j(r,m)=(r(m scaled by τ_j in its shift exponents)−u)/τ_j,
and zero for non-Full. For a shifted row, the scalar limit (1−exp(−τ_j d))/τ_j→d proves additive row shifts in the limit. Compactness: bound each matrix coordinate in a real interval independent of j by the full-matrix right inverse/local rank bounds; product compactness and closure of ultrafilter limits produce the compact volume space. IsVolume requires row-shift law, block additivity, triangular superadditivity and monotonicity. Each is inherited by the rescaled limits via finite inequalities; this relies on uniform bounds, not arbitrary subtraction of unbounded quantities.

Define gap_r(Z,a)=r(mergeRow(Z,a))−1≥0,
  Δ(r,Z)=∫_0^∞ gap_r(Z,a) da,
  δ(w,Z)=∫_0^∞ w(mergeRow(Z,a)) da.
Swap multiplication is swap_Z swap_W=swap_{Z△W}. Rank row-union applied to the two merged rows yields
  gap_r(Z△W,a+b)≤gap_r(Z,a)+gap_r(W,b), a≥0.
The rescaled gap for each singleton obeys C exp(−a). Induct on subsets with a/2 on each operand to obtain an integrable nonincreasing dominating function b_Z on [0,∞). This justifies continuity and interchange of limit and integral using uniform tail control (RiemannSums and SwapDisplacement). Substituting u=τ_j a gives the exact scaling
  δ(zoom_j(r),Z)=τ_j^{-2}Δ(r,Z)=4^jΔ(r,Z).
Testing this exponent matters: scaling by 2^j would be incorrect.

### 5.3 Positive D and uniform Euclidean saturation
Let D=sup{4^j Δ(r,{*}): legal singleton ranks}. Upper tail domination yields finite D. Strict cost lower>1 for some gate row passes to a supporting rank; if no singleton merge increased rank at a=0, all gates would have rank≤1 (allGates_le). So some singleton value R>1; shift monotonicity gives r(mergeRow({x},a))≥R exp(−a)>1 for 0<a<log R. Consequently Δ>0. The transfer lemma compares Riemann sums for matching |Z|4^{j'}=|Z'|4^j using the cost.same property and a maximizing rank at a block diagonal. This proves δ(w,Z)≤D|Z| and the existence of extremizers with δ(w,s)≥D|s| on cardinalities 4^l (eventually_long/exists_long).
For such an extremizer, subadditivity and complement force
  Dn≤δ(w,s)≤δ(w,Z)+δ(w,Z^c)≤D|Z|+D(n−|Z|)=Dn.
Thus equality for every Z. No assumption of Euclidean geometry needed at this step.
Volumes/Main.exists_volumes first selects an extremizer on this closed compact subset for all short full matrices, then for all full matrices keeping the short values fixed (ConvexDuality.exists_extreme). Placewise auxiliary volumes w_{p,ε} obey #P w≤Σ w_p,ε. Compare to dominating zero-place candidates y_p; extremality and the mean inequality force equality for shorts. For arbitrary full matrices, any ultrafilter ε→0+ yields limiting y_p and sandwich with error tending to zero; the short and full extremal conditions imply convergence to w. HasVolumes quantifies uniform C,D over all rings/sites/finite places for fixed U,N. The nonempty coefficient-family branch is required; the empty branch is vacuous. The entire existence result is conditional on the cost axioms and their actual construction.

## 6. Lattice cube and finite layers

RankSpaces builds a lattice from rows over an order O and formal module; DefinableLattices proves image, pullback and volume identities. Let v be a normalized monotone modular valuation. Quotient preorder A≼B iff v(A∨B)=v(B). Null-equivalence holds iff A≼B and B≼A. Modularity and monotonicity prove transitivity and closure under meets/joins; quotient rank is well-defined, strictly increasing because strict inequality requires v(A∨B)>v(A) when A≼B. This is how zero-size nontrivial subobjects are eliminated; not safe to infer strict rank in the original lattice.

Centre/ShortLattices constructs short lattices simultaneously at spots; vol agreement for short matrices allows global vl. Twist tw_a is multiplication by shift(a), vl(tw_a X)=vl(X)−a. Define ex(X,Y)=vl(X∨Y)−vl(Y)≥0 and gap=ex(X,Y)+ex(Y,X). Modularity implies ex(X,Y)−ex(Y,X)=vl(X)−vl(Y); gap is a pseudometric. The lattice corner at e is tw_e(merge(Z,−e)). Its volume equals vl(merge(Z,e)) by swap equivariance. As e→∞ that volume tends to zero by decreasing positive integrable merge functions.
For each n choose e_n≥n such that (n+1)vl(merge(Z,e_n))≤1/(n+1) simultaneously for all Z (finite). ex between corners is bounded by corresponding volume, giving Cauchy behaviour and the stronger scaled vanishing required by LatticeBuilding.exists_mid. Lim consists of coordinatewise Cauchy families along the product/iterated ultrafilter, volume passes through limits. The midpoint approximants enforce midpoint inequalities at a growing enumeration of rationals; continuity extends to reals. This establishes
  ex(tw_a Q_Z,Q_W)=w(mergeRow(Z△W,a)),
and a common midpoint M of Q_empty,Q_all; M is preserved by loc(g,g). Site/gate equivariance of Q_Z follows coordinatewise from loc(g,g) swap_Z=swap_W loc(g,g).
Do not replace midpoint construction by an arbitrary lattice mean. In the general lattice setting the existence of such a midpoint uses LatticeBuilding, not the finite coordinate analogy.

At normalized layer scale ε>0, module layer W=M/tw_ε M. For lifted subgroup X between denominator and M,
  size(X)=vl(lift X)−vl(tw_ε M (in each coordinate)),
  prerank(X)=size(X)/ε.
On Unit, top has size ε; rank-nullity from exact volume for maps/preimages, monotonicity by inclusion. A prerank may identify unequal objects. Layer.exists_limit first quotients each prerank, then uses an unbounded ultrafilter on (k,n) with iterated limits (not an arbitrary simultaneous diagonal). It descends the operator action by preservation of graph subspaces, and obtains complete ranked Lin, module over Op=A[Perm(s→Bool)], with both rank and image-rank convergence. Centre.ConstantLengths computes leading slopes of lengths, ℓ_p, via rescaled Θ_ε with formal shifts multiplied by ε; uses convex slope convergence and the volume product inequality Σ_p(ℓ_none−ℓ_p)≤0. The source equates its coefficient ρ with actual limiting image rank, as required for Lengths; this is a substantive dependency, not a definition by fiat. Independent full derivation of the local length and convex slope constructions remains open.

## 7. From lattice cube to flags

For lattice corner A and midpoint M, ViewFromLattice forms flag y_A(t)=top(tw_t A) from normalized layers and their one-sided derivatives of excess. Its law satisfies
  E[(y_A−a)_+]=ex(tw_a A,M),
  E[(-a−y_A)_+]=ex(tw_a M,A).
Thus E[y_A]=vl(A)−vl(M), and E[y_A²]=auxiliarySquare(A,M) via integration of tail excesses. Source auxSquare(A,B)=2∫_0∞[ex(tw_a A,B)+ex(tw_a B,A)]da, giving on corners
  auxSquare(Q_Z,Q_W)=4D|Z△W|.
The flag distance inequality ||y_Z−y_W||²≤auxSquare(Q_Z,Q_W) uses integrated stop-loss bounds from modular rank, not pointwise random variables on a pre-existing common space.
Midpoint opposite lemma obtains mean sum zero by comparing shifted midpoint and completing a square, and rank(y_A(a)∨y_B(−a))≥1 for all rational a. Joint law has total 1, hence almost surely y_A+y_B≥0 (choose rational between y_A and −y_B if negative), and zero integral forces equality. Then endpoint flags are opposites. The two distance inequalities to endpoint flags and cancellation of cross pairing give
  auxSquare(Q_Z,M)≤Dn.
For opposite corners Z,Z^c, auxSquare=4Dn and midpoint inequality forces equality of both radii Dn. Their midpoint is M and flag pair is opposite almost surely. Since ex(Q_Z,Q_Z^c)=ex(Q_Z^c,Q_Z), their volumes and thus means are equal; opposite means force both zero. Expanding squared distance gives
  <y_Z,y_W>≥D(n−2|Z△W|).
Tail inequality for |Z△W|=1 is the same lattice stop-loss bounded by C exp(−a).
This constructs Fibre carrying centered antipodal flags with prescribed covariance LOWER bound, not yet a full set of independent Gaussian variables or a joint probability model.

## 8. Axes and gates

Let c_Z(i)=+1/2 if i∈Z and −1/2 otherwise. Define vec(ξ)=2√D ξ in Euclidean space, so <vec(c_Z),vec(c_W)>=D(n−2|Z△W|). The corners span: c_{i}−c_empty=e_i. Euclidean flag lemma (Flag/EuclideanFlags) uses antipodality and pair lower bound to get exact isometric additive extension (opposite signs force reverse pair inequality; additivity then follows by comparing norms/pairs for sums represented in this span). For q(ξ):
  pair(qξ,qη)=4D Σ ξ_i η_i,
  q(ξ+η)=qξ+qη, q(c ξ)=c qξ for c≥0.
Flag sum is defined lattice-theoretically using shifted levels and sup/inf. It does not assert that all flags commute as ordinary pointwise random variables. The finite Rademacher model in our tests verifies the covariance and Hamming algebra only.

Gate identity: if a permutation g reads/writes only I, and ξ is constant on I, each level-set corner used to represent ξ either contains all I or none of I. Then loc(g,g) commutes with swap_Z (if I inside Z, inputs to g are swapped on I; if outside, same inputs; outside I, g fixes bits). Corner induction decomposes any ξ with constant-on-I values into positive corner combinations, adding an all-positive or all-negative corner to express level indicators. Fibre.q_maps transfers membership under the operator using the defining flag-sum inclusions. For a coordinate permutation σ, loc(g,g) swap_Z=swap_{σ^{-1}Z}loc(g,g) when g(x)=x∘σ. The script exhaustively tests this orientation, not its inverse. Gates in FirstWorld act on charged-bit model subobjects, not directly on classical Rademacher samples; ordinary bit flips need not preserve that scalar model.
For a singleton ξ=c e_i, difference of adjacent corners and tail_edge (integrated excess) imply
  r(q(c e_i)(|c|(t+1)))≤C exp(−t), c≠0, t≥0.

## 9. Finite-stage heights and admissible coefficients

Height/Defs, Gauge, ConstantGauge and LocalDegrees define generalized length gauges on definable subobjects, built by matrix-image/kernel constructions from constant subspaces. Height/Main considers Sums (objects modulo coordinate reindexing, addition is product). Define Bd(Y,t) by all gauge defects ≤t. For a block Y+Z, projection/retraction to Z gives Bd(Y+Z,t)→Bd(Z,t). Constant objects have t=0 because Σ defects≤0. Bounded matrix entries after a finite shift give a dominating constant subspace. For integral f, Bd(Y+Z,t) gives Bd(ker(f|Y)+fY+Z,t+volume corrections). Let S be additive constant objects, h(x)=inf{t: Bd(x+c,t) for all c∈S}. Nonnegative bounds, domination, and monotonicity ensure nonempty bounded-below sets. InvariantMean constructs a subadditive homogeneous envelope inf of t for which h(n a+z)≤h(z)+nt for all z, n>0 and applies additive separation. A translation-uniform inequality h(a+z)≤h(b+z)+t descends to H(a)≤H(b)+t. It produces additive H≥0, zero on constants. Then
  vol_D(Y)−H(Y)≤[vol_D(ker f)−H(ker f)]+[vol_E(fY)−H(fY)].
No pointwise maximizer is assumed for h. This is the degree fibre condition at the PreDegrees stage, subject to the gauge/length proofs. Lengths.exists_pre uses local linear evaluations t_p of a divisor preserving min; vol_D=Σ_p δ_p(t_p(D),Y); H is height. Direct products follow additivity, and δ(diagonal,D,E)=Σ min(t_p D,t_p E) follows by inclusion and two projections. Graph of operator r is image of x↦(x,r x); at an integral local shift, vol_D(graph)≥ht(graph). This is an actual graph witness rather than an imported morphism hypothesis.
AdmissibleCoefficients takes sequences with integral control outside finite primes, local valuations and product formula, including archimedean none and finite primes S. Eventual_onSite, sizeLe_onSite, moveIndex_onSite and commuting matrices on distinct sites are essential; source verifies coefficient maps, not abstract commutation alone. At finite S the divisor degree equals true divisor degree for a supported divisor once its support is included. PreDegrees graph inequalities yield nonempty_stage. q levels are in closure of definable height-zero objects (gauge height zero on constants and stability of lattice class); not necessarily themselves definable in finite stages.

## 10. Infinite-site and place limit
For each finite J⊂Site choose T⊃J with |T|=4^{|J|}, possible since Site is infinite and 4^{|J|}≥|J|. Index I=(finite subsets of Site)×(finite sets of finite primes), product atTop filter. Choose a refining ultrafilter (proper cofinal filter; unbounded via first cardinality). For any fixed finite site support and divisor support, eventually included. This ensures **same C,D** from HasVolumes for every T,S; choosing different D per stage would not justify the final positive covariance.

### 10.1 Degree limits
Let tame(X_i) mean X_i definable, and for every ε>0 exists definable family Z_i approximating X_i in rank distance≤ε eventually and with eventually bounded heights. Image, kernel, products and preimages preserve tame via the finite PreDegrees inequalities; closed_tame plus unboundedness permit the complete ultralimit Λ. Define continuous volume as limit of vol_D of representative families, with uniform Lipschitz bound once supported divisor places occur. Height is defined via the *closed epigraph*:
  reps={(ΛX,c): tame X and eventually ht_i(X_i)≤c},
  HtLe(Y,c) iff (Y,c) in closure(reps),
  Bdl(Y) iff ∃c HtLe(Y,c),
  ht(Y)=inf{c: HtLe(Y,c)}.
Height is nonnegative on Bdl, inf attained in closed epigraph, height sublevel closed. Density is by tame approximations. Product additivity follows from product upper bound and split lower bound using projections. For integral f the approximation/fibre inequality gives witnesses for kernel and image height split; taking inf on both yields degree exact/fibre. The bounded class is not imposed on all ultralimit objects—only those with finite height. This distinction avoids a false inference from finite ranks to uniform boundedness.

### 10.2 Operators and eventual equalities
OperatorLimits.exists_extend enlarges the domain of representative families while preserving limit relations; needed because q flags may only lie in closure of finite definable objects. Operator graph transfer via integer linear maps, projection and kernel shows that the limiting graph still defines an everywhere-defined unique endomorphism. Product, sum and commutation are encoded by 3- or 4-coordinate intersections of graphs; preservation of meet/comap/map transfers eventual identities. For finite gates supported on J, restriction to T⊃J is a well-defined bijection: if x,y have same restriction then their outputs agree on J by reads, outside J by writes. Surjectivity follows by extending any output and applying inverse global gate; finite surjection is bijection. Index permutation restricts when T contains its support. These statements are not true for arbitrary nonlocal gates on arbitrary finite subsets; the eventually-containing-support quantifier is necessary.
For operator coefficient sequence representatives eventually equal in n, the difference satisfies arbitrarily negative size, in particular negative archimedean divisor. FiniteStage.eq_zero_of_neg: integral graph inequality projected to output gives deg(graph)≤negative divisor-degree·r(image)−nonnegative heights (kernel graph is kernel×0). Since morphism graph has nonnegative degree and rank≥0, output rank=0; strict rank implies output bottom; operator zero. Therefore mat_congr survives eventual equality in coefficient sequence, not only eventual equality of site index. Correct sign depends on degree=vol−ht.

### 10.3 Moment and flag limits
For ξ of finite support, induction using flag add inclusion and rk(sup)≤sum ranks gives positive-tail estimate B exp(−t) beyond c(t+1), choosing c as sum of absolute coefficients (or with added positive base). Apply to −ξ for negative tail; combine with opposite flag relation. FlagLimits.fourth_le bounds pointwise x⁴ by
  c⁴+Σ_{k≥0}(c(k+2))⁴ 1_{x≥c(k+1) or x<−c(k+1)}.
Integral ≤ c⁴+BΣ(c(k+2))⁴exp(−k)<∞ (polynomial times geometric). At negative equality boundary the preceding shell pays the required value. Positive c and nonnegative B derived from tail bound. The uniform fourth moment yields uniform square integrability; merely pointwise flag/weak-law convergence would not preserve pair moments. The source regularizes the limiting steps from below and uses Flag.Lim pair convergence, as well as fourth moment lower semicontinuity. Negative control: variable equals n with probability 1/n², 0 otherwise; weak limit is 0 but second moment always 1, fourth unbounded. Thus the tail dependency cannot be omitted.
Closedness transfers neutral (height zero) levels, and operator closed membership relations survive left regularization. Pairing at finite stages is 4D Σ_{x∈T} ξ(x)η(x); since support of ξ eventually lies in T, eventually equals full finitely supported sum. Hence
  pair(qξ,qη)=4D Σ ξ(x)η(x), 4D>0,
and fourth integrability holds for every single site. All other FirstWorld fields (mat ring map, disjoint-site commutation, index/gate identity, multiplication on finite supports, morphism and movement relations) are extracted by the graph-limit identities and the coefficient lemmas. This is a conditional existence chain only: proving source interfaces true in general requires the upstream dependencies, especially cost and seed.

## 11. Exact independent tests

Run python3 exact_tests.py (standard library, seeded 20261230). test_run.txt records **518,584** assertions passed. All numerical arithmetic is integer or rational. Domains:
- Crossing adjacent flattenings for N=1,2,3,4 and 360 deterministic random Boolean square networks across N=2,3, six edge-size regimes; direct contraction then exact rational Gaussian elimination.
- Near small-generator reductions, dyadic digit recurrence with random signed integers, exact 1/5 diagonal contradiction on all pairs of rational twentieths in [-5,5], sharp 1/4 control, fit arithmetic.
- Swap group and gate absorption on all doubled bitstrings up to 4 sites; all coordinate permutations, sampled local gates, all qualifying swap subsets; no abstract operator action assumed.
- Rademacher covariance of all corner pairs up to 5 sites, bilinear linear-axis tests, exact volume-rescaling for a triangular nonnegative gap, extremal complement arithmetic, coordinate (piecewise-linear) modular-lattice volumes and normalized layer ranks.
- All F2^3 subspaces, all nested quotient layers, meet/join checks; all 512 binary 3×3 matrices and every subspace for rank-nullity and graph ranks; coordinate null-prerank quotient.
- Pointwise fourth-shell bound with rational thresholds; three explicit negative controls for ordinary span versus nearSpan, sharp diagonal error threshold and lost moments on weak limit.
These models illustrate identities and attempt falsification. They do not furnish a GLN FirstWorld, test all circuits or certify an actual ultrafilter limit. No floating-point tolerances.

## 12. Gap register and conclusions

No counterexample to the stated five-stage existence chain was established. The source **does** contain separate theorems for Seed.claim, nonempty_complexityMeasureFamily, HasVolumes, Volumes.fibre, something stronger than merely assuming FirstChargedBitModelsExist. The diagonal arithmetic, cube valuation identities, rank/height and tail interfaces were reconstructed as above. No demonstrated circular dependence on FirstWorld was found in the mapped source imports.
High-priority unresolved proof obligations:
1. Seed.claim is not independently certified by the final diagonal arithmetic. The 78-module planar-crossing machinery, especially approximate uncrossing modulo q, unique planar certificates, compression induction, universal/narrow evaluation are substantial. Verify that the semantics and quantitative bounds in each construction are realized; no shortcut via ordinary matrix ranks.
2. Cost bridge: quantitative transference, affordability/tariff separation, strict lower bound from Seed, free merging, register sizes and limiting cost. Source assertions conditional on these interfaces are not proof of those interfaces.
3. Volume/Centre: supporting functional existence, coordinatewise compact uniform bounds, rank transfer/dominated integrals, midpoint and ConstantLengths, gauge-defect height. Need lemma-level proof replay of every imported fact, not only the algebraic reconstruction.
4. InfiniteSiteLimit: previously audited ultralimit framework plus new tame epigraph, extended operator graphs and regularized flags. Need actual transitive proof-term and axiom list and independent replay. The standard mathematical infrastructure (choice, classical real analysis, quotient semantics, mathlib) is external.
5. Semantics to original number fields and generalized Weil bound remain beyond this audit.

This is a substantial but partial independent reconstruction of the existence pipeline. The entire import closure was retrieved and pinned; approximately 3,508 lexical declaration headings are indexed. It would be inaccurate to label all 183 modules independently proved. AuditFirstModels.lean is an **unexecuted** diagnostic for the pinned project. Run using the matching Lean/Mathlib environment with lake env lean /path/to/AuditFirstModels.lean, capture logs and verify absence of sorryAx/nonstandard axioms; independent checker on exported proof terms remains required. Prior con-ron statement comparison and kernel checks have not delivered a new result in this turn.
