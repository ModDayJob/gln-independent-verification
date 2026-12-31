# Source dependency ledger

Pinned revision: 2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474. 183 modules. This ledger is a lexical declaration index, not a proof-term graph.

- ChargedBits: 3 modules, 181 lines excluding trailing blanks.
- CostComplexityMeasures: 34 modules, 5561 lines excluding trailing blanks.
- Cube: 39 modules, 6047 lines excluding trailing blanks.
- Defs: 3 modules, 169 lines excluding trailing blanks.
- Flag: 13 modules, 2111 lines excluding trailing blanks.
- Flow: 2 modules, 232 lines excluding trailing blanks.
- LinearAlgebra: 4 modules, 633 lines excluding trailing blanks.
- PlanarCrossing: 78 modules, 12551 lines excluding trailing blanks.
- Ultralimits: 7 modules, 901 lines excluding trailing blanks.

## Module-by-module declaration index

### GaussianModel/Foundations/ChargedBits/Defs.lean

- 10: structure IsGate (I :
- 14: structure Charges (L :
- 33: class ChargedBitModelsExist : Prop
- 37: class ChargedBitModelsWithSwapsExist : Prop

### GaussianModel/Foundations/ChargedBits/InitialAction.lean

- 7: def IsMorphism {L :
- 10: structure FirstWorld (K :
- 37: class FirstChargedBitModelsExist : Prop

### GaussianModel/Foundations/ChargedBits/LargeMatrices.lean

- 8: abbrev Spot := Option
- 12: def Spot.abs : Spot
- 19: theorem abs_nonneg : 0
- 24: theorem abs_mul_le : v.abs
- 29: theorem abs_sum_le {α :
- 47: def Admissible (a :
- 49: def SizeLe (a :
- 55: theorem of_zero_one (h :
- 58: theorem neg (h :
- 60: theorem add (ha :
- 68: theorem mul [∀ n,
- 80: def Large : Subring
- 88: structure LargeMatrices (L :

### GaussianModel/Foundations/CostComplexityMeasures/ApproximateSpans/BohrTransference.lean

- 9: def Hull (H :
- 12: lemma Hull.mono {T :
- 15: lemma Hull.comp {S :
- 19: def expTwoPiI₂ (x :
- 21: lemma expTwoPiI_add₁₁ (x y
- 28: lemma expTwoPiI_sum₄ (s :
- 31: lemma expTwoPiI_pow₂ (x :
- 34: lemma exponential_int (n :
- 37: lemma integral_expTwoPiI₂ (n :
- 46: lemma norm_constant_le (s :
- 53: lemma norm_mean_le (s :
- 70: lemma norm_wave_add_one_sq_le (x :
- 83: lemma Hull.near {x :
- 135: theorem Hull.rounds {x :
- 151: theorem Hull.mem_nearSpan [CharZero K]
- 167: theorem hull_of_mem_nearSpan {T :

### GaussianModel/Foundations/CostComplexityMeasures/ApproximateSpans/TensorProduct.lean

- 7: theorem Dual.near_iff_hull {α β
- 17: theorem near_kronecker : ∃

### GaussianModel/Foundations/CostComplexityMeasures/AuxiliaryRegisters/FunnelsWithGap.lean

- 12: lemma bdd_mul {S :
- 16: lemma abs_ite_le {p :
- 19: def Gen (H M
- 25: lemma self (h :
- 27: lemma mono (h :
- 30: lemma bind (h :
- 41: def pairHom (ℓ :
- 44: lemma sum (a :
- 51: lemma map {Q :
- 72: lemma exists_digits (n :
- 86: def Through (b :
- 89: lemma tens_mul_tens (S :
- 98: lemma mono (h :
- 102: lemma trans (h :
- 109: lemma comp (h :
- 116: lemma equiv (h :
- 123: protected lemma tens (h
- 130: lemma digits (h :
- 156: lemma net_of_funnel [Nonempty A]
- 170: lemma narrow {O :
- 189: lemma rung_submatrix_swap {U :
- 193: lemma narrow' {O :

### GaussianModel/Foundations/CostComplexityMeasures/AuxiliaryRegisters/Main.lean

- 10: lemma exists_sizes (T :
- 48: theorem batches_holds : Batches

### GaussianModel/Foundations/CostComplexityMeasures/AuxiliaryRegisters/SingleStep.lean

- 11: def stage (T :
- 14: def Part (T :
- 19: structure Sizes (T :
- 38: lemma card_prod_le {m n
- 47: lemma one_le : 1
- 49: lemma up {m n
- 52: lemma up' {n :
- 54: lemma words {C :
- 58: lemma leg {C :
- 62: lemma talk (hj :
- 66: lemma bdd_power (hj :
- 71: lemma bdd_stage (hj :
- 74: lemma wires_le_of_log_le (hp :
- 88: lemma finish_plain (hj :
- 116: lemma finish_narrow (hj :
- 144: lemma exists_split (hn :
- 154: lemma one_split {p' q'
- 164: lemma insert {κ D
- 213: lemma run {κ D

### GaussianModel/Foundations/CostComplexityMeasures/ComplexityCalculus/ArrayFamilies.lean

- 11: lemma tens_mul {A B
- 19: lemma spare_map {A B
- 31: def Made : Prop
- 35: def Built : Prop
- 38: lemma half_mul_le {δ :
- 42: lemma mono (h :
- 50: lemma le (h :
- 56: lemma sum_pull [Moderate S
- 76: protected lemma pull (h
- 84: lemma bilinear {E F
- 116: protected lemma tens (h
- 125: lemma mul {T' :
- 134: lemma built [∀ ω,

### GaussianModel/Foundations/CostComplexityMeasures/ComplexityCalculus/AuxiliaryRegisters.lean

- 17: lemma weaken (h :
- 22: lemma le (h :
- 27: lemma smul (h :
- 37: lemma sum (s :
- 51: lemma of_net {Z :
- 71: lemma one [∀ ω,
- 78: lemma sum_pull (h :
- 90: protected lemma pull (h
- 98: protected lemma tens (h
- 110: lemma mul {T' :
- 118: lemma cancel [∀ ω,

### GaussianModel/Foundations/CostComplexityMeasures/ComplexityCalculus/Expansion.lean

- 11: abbrev Pol (K :
- 16: def HasLogSizeLe (v :
- 23: lemma mono (h :
- 25: lemma mul (h :
- 29: lemma sum {s :
- 40: lemma int {z :
- 49: def sel (P :
- 55: lemma Near.mono {F :
- 58: protected lemma Near.sel [Fintype
- 78: def HasBoundedExpansion (v :
- 87: lemma mono (h :
- 94: lemma of_near {Z :
- 102: lemma smul (h :
- 113: lemma sum {s :
- 124: protected lemma sel [Fintype
- 141: lemma kronecker : ∃
- 170: lemma exists_cover (E :
- 185: lemma HasBoundedExpansion.enlarge {A B

### GaussianModel/Foundations/CostComplexityMeasures/ComplexityCalculus/FixedParameterComplexity.lean

- 13: lemma power_one [DecidableEq A]
- 17: lemma power_mul [Fintype A]
- 32: def HasComplexityLe : Prop
- 37: lemma weaken (h :
- 47: lemma le (h :
- 50: lemma smul (h :
- 58: protected lemma pull (h
- 68: lemma one [∀ n,
- 77: protected lemma tens (h
- 86: lemma cancel [∀ n,
- 98: lemma mul {T' :
- 103: protected lemma power (h
- 114: lemma le_of_le_power {m :
- 133: lemma add {a b

### GaussianModel/Foundations/CostComplexityMeasures/ComplexityCalculus/FunnelDirectSums.lean

- 12: lemma joins_left (ρ :
- 15: lemma joins_right (ρ :
- 27: lemma HasComplexityLe.sort {G :
- 55: lemma MLe.part (h :
- 65: lemma MLe.tri {b :
- 71: lemma MLe.copies {r :
- 93: lemma MLe.unit [Nonempty μ]
- 125: lemma exists_lift {X₀ Y₀

### GaussianModel/Foundations/CostComplexityMeasures/ComplexityCalculus/GatesAndShifts.lean

- 17: def base (ε :
- 28: lemma exists_idx : ∃
- 35: def idx : ℕ
- 37: abbrev Ix (n :
- 39: instance (n : ℕ)
- 41: lemma ev {p :
- 44: lemma N_idx : ∀ᶠ
- 47: instance (ε : ℝ)
- 55: lemma val_zero : ∀ᶠ
- 59: def Tiny (r :
- 64: lemma Small.tiny (h :
- 72: lemma rate_le (c :
- 78: lemma mono (h :
- 81: protected lemma zero :
- 83: protected lemma one :
- 86: lemma add (h :
- 93: lemma neg (h :
- 98: lemma mul (h :
- 108: lemma tiny_of_int (hε :
- 126: lemma intLoc_le : Φ.intLoc
- 129: lemma local_of_intLoc {x :
- 148: def entry (x :
- 151: lemma coeff_entry (x :
- 157: lemma exists_support {ι κ
- 165: lemma eventually_hasCoefficientBound_entry {ι κ
- 178: abbrev Reg (s :
- 180: def Takes {m :
- 185: def rep (n :
- 190: lemma rep_eq : ∀ᶠ
- 195: lemma rep_single : ∀ᶠ
- 199: lemma rep_add (x y
- 207: lemma rep_mul (x y
- 230: lemma rep_matrix {ι κ
- 243: def gate (n :
- 251: lemma rep_term : ∀ᶠ

### GaussianModel/Foundations/CostComplexityMeasures/ComplexityCalculus/IntegerArrayCostShort.lean

- 14: abbrev intCastMatrix₃ (Z :
- 16: def Base.plain : Base
- 18: lemma HasComplexityLe.shot (hQ :
- 37: lemma HasComplexityLe.rough (hQ :
- 42: lemma HasComplexityLe.isBuiltFromBoundedLadders_of_hasComplexityLe (h :
- 49: lemma exists_net_power : ∃
- 68: lemma IsBuiltFromBoundedLadders.uniform (h :
- 92: lemma IsBuiltFromBoundedLadders.le (h :

### GaussianModel/Foundations/CostComplexityMeasures/ComplexityCalculus/LargeNumbers.lean

- 15: def HasCoefficientBound (v :
- 17: lemma HasCoefficientBound.prod {κ θ
- 31: def sums (E :
- 33: lemma support_prod {E :
- 45: lemma sum_single_coeff {E :
- 49: lemma Linear.few_card_sums_of_linear {Ω :
- 52: lemma Linear.hasCoefficientBound_prod {Ω :
- 63: lemma HasComplexityLe.zero (h :
- 72: lemma HasComplexityLe.trivial (G :
- 124: lemma HasComplexityLe.any [∀ n,

### GaussianModel/Foundations/CostComplexityMeasures/ComplexityCalculus/LimitingComplexity.lean

- 14: def least (P :
- 19: lemma least_nonneg : 0
- 21: lemma least_le (h :
- 26: lemma le_least (h0 :
- 29: lemma least_mono (h0 :
- 38: lemma MLe.congr {Q :
- 46: lemma bounded_zero (Φ :
- 50: lemma le_any (h :
- 58: lemma le_local (h :
- 77: lemma rep_shift (Φ :
- 88: def bits (i j
- 90: lemma talk (c :
- 94: def Within : Prop
- 98: def cost : MatFun
- 102: lemma Within.mono (h :
- 105: lemma exists_within (hv :
- 124: lemma within_shift (e :
- 128: lemma cost_auxFunctional_shift (hv :
- 134: lemma complexity_fromBlocks_le_add (hv :
- 146: lemma one_add_complexity_le_fromBlocks_one (hv :
- 176: theorem isComplexityMeasure_limit (hv :
- 206: theorem product {P :
- 231: theorem compare (hε :

### GaussianModel/Foundations/CostComplexityMeasures/ComplexityCalculus/MergingBound.lean

- 13: lemma exists_gate_perm₂ (g :
- 35: lemma Coeffs.le_merge {J :
- 65: theorem same {A' s'
- 77: theorem complexity_mergeRow_le (j :
- 97: theorem exists_one_lt_complexity : ∃

### GaussianModel/Foundations/CostComplexityMeasures/ComplexityCalculus/ModerateNumbers.lean

- 9: structure Base where
- 17: lemma Base.slight (Q :
- 22: structure Scale (Q :
- 28: def Base.std (Q :
- 32: abbrev Scale.over (s :
- 36: lemma Scale.ev_over {s :
- 41: def Scale.sz (ω :
- 43: lemma Scale.le_sz (ω :
- 45: lemma Scale.sz_nonneg (ω :
- 47: lemma Scale.base {p :
- 50: lemma Scale.large (c :
- 54: lemma Scale.slight (C :
- 59: def Poly (f :
- 61: def IsSubexponential (f :
- 63: class Linear (j :
- 66: instance : Linear S
- 68: class Moderate (A :
- 71: class Low (Q :
- 76: lemma Linear.of_le {j j'
- 81: lemma Linear.over {j :
- 89: lemma const (c :
- 93: protected lemma exp (C
- 95: lemma mul (h :
- 102: lemma pow (h :
- 107: lemma mono (h :
- 111: lemma ev (h :
- 121: lemma Scale.poly (A :
- 124: instance (A : Type)
- 126: instance Moderate.prod (A B
- 129: instance (A : Type)
- 132: instance Low.prod (A B
- 139: instance Low.pi (A :
- 145: instance Moderate.pi (j :
- 158: def Scale.sp (C :
- 160: instance (C : ℝ)
- 162: lemma Scale.le_sp_of_le_exp {C :
- 166: lemma Scale.poly_auxiliarySize (C :
- 174: instance (C : ℝ)
- 176: lemma IsSubexponential.of_le {j f
- 190: lemma card_prods_le {M :

### GaussianModel/Foundations/CostComplexityMeasures/ComplexityCalculus/ProductFormula.lean

- 17: lemma zero_apply {a :
- 19: lemma sz_zero {κ r
- 21: lemma HasBoundedExpansion.product {A B
- 67: def Each : Prop
- 71: lemma spare_ind {A B
- 75: lemma Each.built (h :
- 91: lemma Built.each [Nonempty P]
- 119: lemma Built.each_zero (h :
- 124: def Pol.over (O :
- 133: theorem HasComplexityLe.product [Nonempty P]
- 149: theorem HasComplexityLe.compare {L :

### GaussianModel/Foundations/CostComplexityMeasures/ComplexityCalculus/RegisterMatrices.lean

- 10: abbrev Op (K X
- 14: def flat {X :
- 19: lemma flat_mul {X :
- 23: def row {X :
- 26: lemma joins_holder {τ τ'
- 36: def MLe (m :
- 40: def OLe (σ :
- 43: lemma MLe.le (h :
- 46: lemma OLe.smul (h :
- 52: lemma MLe.mul {m' :
- 57: lemma MLe.holder {m' :
- 61: lemma MLe.add (h :
- 69: protected lemma MLe.pull {m'
- 75: protected lemma OLe.single [DecidableEq
- 83: lemma OLe.one : OLe
- 86: protected lemma OLe.row (h
- 94: lemma OLe.merge (h :

### GaussianModel/Foundations/CostComplexityMeasures/ComplexityCalculus/RegisterSizes.lean

- 9: lemma IsBuiltFromBoundedLadders.mono {A B
- 15: def SwapLe (ρ x
- 17: lemma swapLe_talk {ρ :
- 20: lemma SwapLe.le {K :
- 25: lemma exists_talk (h :
- 56: structure Sizes where
- 66: theorem exists_sizes (h1 :

### GaussianModel/Foundations/CostComplexityMeasures/ComplexityCalculus/ThreeShears.lean

- 13: lemma log_two_le : log
- 15: lemma HasComplexityLe.sum {A B
- 27: lemma power_swap (X :
- 34: lemma le_swap {δ :
- 45: lemma le_row {n :
- 78: theorem three_shears {σ :

### GaussianModel/Foundations/CostComplexityMeasures/ComplexityCalculus/TriangularBlocks.lean

- 10: lemma exists_code {k :
- 24: lemma HasComplexityLe.graded (h :
- 45: def prods (w :
- 47: lemma moderate_prods {Ω :
- 56: lemma HasComplexityLe.inflate (h :
- 93: lemma HasComplexityLe.deflate (h :

### GaussianModel/Foundations/CostComplexityMeasures/Defs.lean

- 7: structure Coeffs (K A
- 24: def Coeffs.Small (Φ :
- 27: def Coeffs.Bounded (Φ :
- 29: structure Coeffs.Covers (Φ :
- 38: def zero : AbsoluteValue
- 43: abbrev State (s :
- 45: def swapPerm (Z :
- 51: def Gam : Subgroup
- 54: def loc (g h
- 57: def swap (Z :
- 60: abbrev Lam := MonoidAlgebra
- 62: def term (a :
- 65: def shift (e :
- 68: def Coeffs.int (Φ :
- 72: def Coeffs.intLoc (Φ :
- 76: def mergeRow (Z :
- 81: abbrev MatFun (Λ :
- 83: structure IsComplexityMeasure {s :
- 106: structure ComplexityMeasureFamily where

### GaussianModel/Foundations/CostComplexityMeasures/Ladders/Basic.lean

- 10: lemma abs_sum_le_card [Fintype J]
- 16: lemma abs_mul_le {m n
- 20: lemma Bdd.mono {T :
- 24: def pull {R :
- 31: lemma intro [Fintype J]
- 38: lemma mono (h :
- 42: lemma bdd (h :
- 47: lemma one [DecidableEq A]
- 54: protected lemma pull (h
- 65: protected lemma tens {V
- 76: lemma mul [Fintype A]
- 92: lemma intro [Fintype C]
- 102: lemma mono (h :
- 106: protected lemma pull (h
- 113: protected lemma tens {S
- 122: lemma sum [Fintype J]
- 145: lemma one_le (h :
- 149: lemma mono (h :
- 153: lemma scale {τ₁ ρ₁
- 160: protected lemma tens {S
- 170: lemma sum_pull [Fintype J]
- 183: lemma ladder_of_rung [Fintype A']
- 192: lemma one [Fintype A]
- 196: lemma rung (h :
- 207: lemma bdd (h :
- 213: def Joins (τ₁ ρ₁
- 218: lemma Net.mul [Fintype A]

### GaussianModel/Foundations/CostComplexityMeasures/Ladders/Defs.lean

- 10: def Bdd {α β
- 12: def pair (ℓ :
- 14: def Near (H :
- 19: abbrev Arr (A B
- 23: def tens (T :
- 26: def power (k :
- 30: def spare (n :
- 33: def HasTwoPartyFactorization (b :
- 37: def Ladder (b :
- 41: def Net (τ ρ
- 47: def Shot (ρ ρ'
- 51: def IsBuiltFromBoundedLadders (ρ ρ'
- 55: def Rough (ρ ρ'
- 61: def swapArray : Arr
- 63: def mergeArray (n :
- 67: def partialSwapArray (n r
- 72: def SwapArrayLowerBound : Prop
- 75: def FreeMerging : Prop
- 81: def Batches : Prop

### GaussianModel/Foundations/CostComplexityMeasures/Main.lean

- 10: noncomputable def Sizes.complexityMeasureFamilyOfSizes (z
- 26: theorem nonempty_complexityMeasureFamily (h :

### GaussianModel/Foundations/CostComplexityMeasures/SupportingFunctionalsPrice/ArrayNetworks.lean

- 8: def ind (p :
- 10: lemma ind_eq (p :
- 12: lemma ind_and (p q
- 15: lemma abs_ind (p :
- 17: lemma ind_forall {ι :
- 23: def mass (m :
- 25: lemma mass_nonneg (m :
- 27: lemma abs_le_mass (m :
- 30: lemma mass_le {m :
- 33: lemma mass_comp {m :
- 41: lemma mass_ind (a :
- 44: def pushforwardWeight (f :
- 46: lemma mass_pushforwardWeight_le (f :
- 56: def contr (m :
- 58: lemma contr_comp (m :
- 63: lemma contr_ind (x :
- 67: lemma contr_pushforwardWeight (f :
- 72: lemma contr_mul (m :
- 78: lemma mass_prod (m :
- 81: lemma mass_prod_le {m :
- 92: def Rel.val (T :
- 94: def Res (b :
- 99: lemma Res.mono (H :
- 102: lemma Res.trans (H :
- 109: lemma res_pull (u :
- 112: lemma res_of_le {T R
- 119: lemma Res.mul (H :
- 128: lemma Res.push [Nonempty β]
- 155: lemma res_single {Y :

### GaussianModel/Foundations/CostComplexityMeasures/SupportingFunctionalsPrice/Constructions.lean

- 11: def Spans (H M
- 15: lemma Spans.self (h :
- 17: lemma Spans.mono (h :
- 21: lemma Spans.trans (h :
- 34: lemma Spans.map {𝒩' :
- 47: lemma Spans.mask {𝒩' :
- 53: lemma Spans.pull {𝒩' :
- 62: def IsNetworkOn (b :
- 64: lemma Res.right {f :
- 67: lemma Res.spans {f :
- 75: def Made (b H
- 78: lemma Spans.made {T :
- 81: lemma val_mul (U T
- 85: lemma Made.mul (h :
- 92: lemma Made.mono (h :
- 98: def Builds (t :
- 102: abbrev From (s t
- 104: lemma from_of_le (h :
- 110: lemma Builds.mono (h :
- 112: lemma Builds.cut (h :
- 129: lemma Builds.mul (u :
- 134: lemma Builds.pow {n :
- 145: theorem rules : Rules
- 153: lemma From.trans (h :
- 155: lemma From.mul {s' t'
- 158: lemma From.pow (h :
- 163: lemma from_of_res {S T
- 177: lemma from_guess {S T
- 187: lemma Builds.round {T :
- 209: lemma Builds.push (h :
- 214: lemma wire_from_wire_mul_wire (a b
- 223: lemma from_star (t :
- 238: abbrev IsMonotoneAdditiveOnArrays (p :
- 244: lemma one : p
- 246: lemma pow (t :
- 251: lemma of_from (h :
- 253: lemma mono (h :
- 255: lemma triangle (a b
- 258: lemma push (g :
- 261: lemma link (a b

### GaussianModel/Foundations/CostComplexityMeasures/SupportingFunctionalsPrice/CycleNetworks.lean

- 11: abbrev cycRel : Rel
- 14: def cyc (a b
- 17: lemma cyc_mul (a b
- 21: lemma cyc_pow (a b
- 24: lemma cyc_le (a b
- 29: def Cyc (N :
- 37: lemma contr_succ [Fintype α]
- 43: lemma contr_four [Fintype α]
- 48: lemma contr_cyc (m :
- 60: lemma Res.cyc [Fintype α]
- 71: lemma pushforwardWeight_pushforwardWeight_of_leftInverse {β :
- 77: lemma Cyc.res [Fintype α]
- 96: lemma Cyc.flip {f :
- 104: lemma Cyc.narrow [Fintype A]
- 128: lemma Cyc.of_ladder {p q
- 137: lemma Cyc.ladder {p q
- 152: def lg (X :
- 154: lemma logCard_nonneg₂ (X :
- 156: lemma exists_bits (X :
- 163: def lift {R :
- 166: lemma res_of_net [Fintype A]

### GaussianModel/Foundations/CostComplexityMeasures/SupportingFunctionalsPrice/FreeMerging.lean

- 7: lemma from_cyc (t :
- 20: theorem isBuiltFromBoundedLadders_of_forall_lt {A B
- 43: abbrev swapRel : Rel
- 45: lemma le_swapRel : link
- 49: lemma IsMonotoneAdditiveFunctionalOfPrice.swap {p :
- 64: abbrev mergeRel (n :
- 71: def Swaps (i :
- 75: lemma exists_swaps : ∃
- 78: lemma from_merges : From
- 121: theorem freeMerging : FreeMerging

### GaussianModel/Foundations/CostComplexityMeasures/SupportingFunctionalsPrice/FunctionalComparison.lean

- 11: lemma Made.nonempty {b H
- 21: lemma IsMonotoneAdditiveFunctionalOfPrice.grid {p :
- 67: lemma spans_of_near {F} (h
- 75: lemma near_of_spans {𝒩 :
- 90: abbrev quad (r :
- 93: lemma exists_spare {T :
- 109: theorem IsMonotoneAdditiveFunctionalOfPrice.quad_le_log_bound {p :
- 173: theorem isBuiltFromBoundedLadders_of_builds {T :

### GaussianModel/Foundations/CostComplexityMeasures/SupportingFunctionalsPrice/FunctionalExistence.lean

- 9: structure Rules (B :
- 17: structure Good (B :
- 23: structure IsMonotoneAdditiveFunctionalOfPrice (B :
- 30: def marginal (f :
- 32: lemma Good.anti (h :
- 37: lemma Good.term_nonneg (h :
- 42: lemma Good.tendsto (h :
- 46: lemma Good.marginal_le (h :
- 49: lemma Good.marginal_self (h :
- 55: lemma Good.marginal_along (h :
- 60: lemma Good.one (h :
- 62: lemma Good.marginal (h :
- 85: lemma Good.iInf {ι :
- 100: theorem Good.exists_functional_le_and_eq_of_mul (h :
- 122: structure Tariff (Ψ :
- 130: lemma Tariff.pow (t :
- 135: def Affords (B :
- 138: lemma Affords.eventually {T x
- 150: theorem exists_good (r :
- 205: theorem affords (r :

### GaussianModel/Foundations/CostComplexityMeasures/SupportingFunctionalsPrice/Main.lean

- 7: lemma Builds.absorb {P Q
- 19: def partyIndex (n :
- 21: def cut {n :
- 24: lemma cut_party_eq_ite {n :
- 28: lemma exists_rows (h :
- 68: theorem swapArrayLowerBound_of_claim (h :

### GaussianModel/Foundations/CostComplexityMeasures/SupportingFunctionalsPrice/MainTheorem.lean

- 8: lemma exists_digits (D :
- 21: lemma Cyc.squares {n p
- 59: def Thin (R :
- 61: lemma thin : Tariff
- 65: lemma isThin {k u
- 77: theorem not_affords (h :

### GaussianModel/Foundations/CostComplexityMeasures/SupportingFunctionalsPrice/ZeroOneArrays.lean

- 6: structure Rel (P :
- 19: instance : Preorder (Rel
- 26: abbrev one : Rel
- 28: abbrev mul (T R
- 31: abbrev pi {ι :
- 35: abbrev push [Fintype P]
- 38: abbrev equalityWire (a b
- 41: lemma mul_le {T T'
- 45: lemma push_le [Fintype P]
- 51: def Stock (P :
- 53: instance : PartialOrder (Stock
- 55: def Rel.st (T :
- 57: lemma st_surj (t :
- 59: lemma st_le {T R
- 62: lemma st_eq {T R
- 67: instance : Mul (Stock
- 70: instance : One (Stock
- 72: lemma st_mul (T R
- 74: lemma st_one : (1
- 76: instance : CommMonoid (Stock
- 88: instance : IsOrderedMonoid (Stock
- 91: lemma Stock.one_le (t :
- 96: lemma Stock.pow_le (t :
- 98: lemma st_prod {ι :
- 115: lemma st_pow (T :
- 118: def push [Fintype P]
- 127: lemma push_st [Fintype P]
- 131: def link : Stock
- 133: abbrev bitWire : Stock
- 148: lemma link_comm : link
- 150: lemma link_le (h :
- 154: lemma link_pow (k :
- 158: lemma link_le_bitWire_pow {k :
- 161: lemma bitWire_pow_le_link {k :

### GaussianModel/Foundations/Cube/Centre/ConstantLengths.lean

- 8: def 𝒩₂ : Ultrafilter
- 10: theorem tendsto_twice {f :
- 14: theorem tendsto_slope {φ :
- 23: def θ : Op
- 28: def Θ (ε :
- 42: theorem Θ_local (ε :
- 46: theorem map_single (ε e
- 49: theorem θ_local (f :
- 51: theorem eventually_order {w :
- 58: theorem Lat.Maps.smul_mem {γ :
- 63: structure Centre where
- 71: abbrev J := {X
- 74: theorem bounded : Φ.Bounded
- 76: theorem smul_mem (k n
- 91: def approx (m :
- 94: theorem approx_left (a :
- 100: def ℓ : ConstFun
- 103: theorem tendsto_ℓ (m :
- 119: theorem tendsto_approx (m :
- 123: theorem defect (m :
- 128: def ρ : ConstFun
- 132: theorem θ_mem (n :
- 136: theorem Len_zero : (base
- 141: theorem tendsto_ρ : Tendsto
- 146: theorem linear {b :
- 153: theorem slope_le {b :
- 166: theorem ℓ_nonneg (m :
- 169: theorem slope_bound {b :
- 180: theorem ℓ_one [DecidableEq κ]
- 184: theorem isLength : IsLength
- 216: def lengths : Lengths

### GaussianModel/Foundations/Cube/Centre/LatticeBuilding.lean

- 7: theorem convex_of_increments {φ :
- 30: class Building (α :
- 45: def twIso (a :
- 48: theorem tw_sup (a :
- 49: theorem tw_inf (a :
- 50: theorem tw_anti (X :
- 51: theorem tw_le (X :
- 52: theorem le_tw (X :
- 53: theorem latticeVolume_add_le_of_le_sup_inf (X Y
- 56: def ex (X Y
- 58: def gap (X Y
- 60: theorem ex_eq (X Y
- 61: theorem ex_swap (X Y
- 62: theorem ex_nonneg (X Y
- 63: theorem ex_of_le (h :
- 64: theorem gap_nonneg (X Y
- 66: theorem ex_tw_right (a :
- 68: theorem ex_triangle (X Y
- 71: theorem ex_mono (h :
- 74: theorem ex_sup (X Y
- 79: theorem ex_inf (X Y
- 84: theorem abs_vl_sub_le_gap (X Y
- 87: theorem convex_ex (X M
- 97: def IsMid (A B
- 99: theorem ex_two_le (A B
- 102: theorem mid_defect (A B
- 106: def mid (A B
- 110: theorem mid_mono (A B
- 112: theorem mid_le {A B
- 117: theorem mid_split (A B
- 121: theorem ex_mid (A B
- 126: def 𝒩 : Ultrafilter
- 128: theorem 𝒩_le : (𝒩
- 130: def Vanishes (G :
- 132: theorem Vanishes.add {G H
- 135: theorem Vanishes.of_le {G H
- 138: theorem Vanishes.small {G :
- 141: theorem tendsto_ultra {I :
- 145: theorem Vanishes.tendsto {G :
- 150: structure IsCau (X :
- 153: theorem IsCau.op {f :
- 160: def Lim : Sublattice
- 162: theorem Lim.cauchy (X :
- 164: private theorem tendsto_aux (X
- 167: instance : Building (Lim
- 179: theorem tendsto_volume₂ (X :
- 180: theorem tendsto_ex (X Y
- 182: theorem exists_mid (A B

### GaussianModel/Foundations/Cube/Centre/Layer.lean

- 9: theorem exists_action {L L'
- 47: theorem exists_limit {I :
- 78: structure Layer (R V
- 86: def W : Type
- 87: instance : AddCommGroup l.W
- 88: instance : Module R
- 90: def q : l.M
- 91: theorem q_eq_zero {x} :
- 92: theorem q_surjective (w :
- 94: def lift (X :
- 97: def down (X :
- 102: theorem mem_lift {x} :
- 103: theorem mem_down {X :
- 105: theorem mem_lift' {x} :
- 112: theorem lift_mono (h :
- 113: theorem lift_inf : l.lift
- 116: theorem lift_down (X :
- 120: theorem down_lift (X :
- 126: theorem lift_comap (f :
- 133: theorem lift_map (f :

### GaussianModel/Foundations/Cube/Centre/LocalLength.lean

- 10: def Local (m :
- 14: theorem Local.shift (h :
- 15: theorem Local.one [DecidableEq κ]
- 16: theorem Local.rows (h :
- 18: theorem Lat.shift_mem {X :
- 24: def len (m :
- 27: def kept (m :
- 31: theorem isLat_kept (h :
- 33: theorem len_eq (h :
- 36: theorem len_nonneg : 0
- 38: theorem len_mono (h :
- 41: theorem len_submod {m' :
- 49: theorem len_sub_le {m' :
- 59: theorem len_shift_le [DecidableEq κ]
- 67: theorem convex_len (h :
- 77: theorem abs_len_sub (h :
- 92: theorem exists_matrix (m :
- 101: def Len (m :
- 104: theorem vanishes (ι :
- 110: theorem tendsto_len (h :
- 114: theorem uniform (h :
- 119: theorem convex_Len (h :
- 125: def eps (k :
- 127: theorem eps_pos (k :
- 128: theorem tendsto_eps {b :
- 136: def place : Option
- 140: theorem len_defect (k :
- 145: theorem tendsto_Len (p :

### GaussianModel/Foundations/Cube/Centre/LocalModules.lean

- 10: structure Model (G :
- 19: structure Spot (Φ :
- 26: def Spot.order (ω :
- 35: theorem shift_local (e :
- 36: theorem term_short (γ :
- 38: theorem Spot.clear (ω :
- 44: theorem Spot.open_iff (ω :
- 56: theorem full_rows {m :
- 66: abbrev spot : Spot
- 69: def base : Model
- 71: theorem eventually_int (x :
- 80: def measure : Measure
- 103: theorem open_mul {o :
- 107: theorem vol_map_le (hX :
- 116: theorem vol_shift [DecidableEq ι]
- 125: theorem vol_short {X :

### GaussianModel/Foundations/Cube/Centre/Main.lean

- 13: instance : Module (Op
- 15: instance : Unbounded (𝒩₂
- 21: def layer : Layer
- 28: theorem lift_top : (c.layer
- 29: theorem lift_bot : (c.layer
- 31: theorem lift_map' (f :
- 34: theorem lift_comap' (f :
- 37: theorem app_eq (f :
- 39: def lin : Lin
- 48: instance : Module (Op
- 50: instance : Acts (Op
- 57: def size (X :
- 60: theorem size_exact (f :
- 67: theorem size_top : c.size
- 69: def prerank : Prerank
- 79: theorem rank_eq (X :
- 82: theorem lift_top_layer (X :
- 86: def top (X :
- 89: theorem mem_top {X :
- 92: theorem rank_top (X :
- 97: theorem rank_image (f :
- 112: theorem top_sup {X Y
- 122: theorem _root_.GaussianFoundations.Cube.Volumes.fibre (G :

### GaussianModel/Foundations/Cube/Centre/ShortLattices.lean

- 12: def box (X :
- 15: def mulBy (r :
- 16: theorem mem_mulBy {r :
- 20: theorem mulBy_inf (r :
- 21: theorem mulBy_mono (r :
- 23: theorem box_inf (X Y
- 24: theorem box_sup (X Y
- 26: theorem box_mulBy [Fintype κ]
- 30: def incl (Λ :
- 31: theorem act_incl [DecidableEq κ]
- 33: theorem comap_incl [DecidableEq κ]
- 36: theorem box_le [Fintype κ]
- 45: structure IsShort (X :
- 50: theorem IsShort.tw {X :
- 56: def Lat (_ :
- 58: instance : Lattice (Lat
- 71: def on (X :
- 72: theorem is (X :
- 73: theorem ext {X Y
- 74: theorem le_def {X Y
- 78: abbrev sum (X :
- 80: theorem def_sum (X :
- 85: theorem isLat (X :
- 89: def twist (c :
- 90: theorem on_twist (c :
- 92: instance : Building (Lat
- 109: theorem mem_tw {c :
- 112: theorem vol_one (ω :
- 115: theorem vol_sum (ω :
- 139: theorem latticeVolume_eq_of_gate {X Y
- 146: theorem span_mergeRow (ω :
- 154: def merge (Z :
- 166: theorem latticeVolume_merge (Z :
- 170: theorem vl_merge_empty : vl
- 174: theorem unit_le (Z :
- 175: theorem latticeVolume_merge_nonneg (Z :
- 177: theorem line_anti (ω :
- 182: theorem merge_anti (Z :
- 185: def corner (Z :
- 190: theorem latticeVolume_corner (Z :
- 192: theorem ex_corner_le (Z :
- 198: theorem tendsto_corner (t :
- 210: def Maps (γ :
- 214: theorem Maps.sup (h :
- 215: theorem Maps.inf (h :
- 216: theorem Maps.tw (h :
- 218: theorem Maps.mid (h :
- 222: theorem maps_corner {Z Z'
- 231: theorem exists_cube [Fintype s]

### GaussianModel/Foundations/Cube/Centre/ViewFromLattice.lean

- 9: theorem tendsto_of_integrable {ψ :
- 15: theorem tail_integral {G ψ
- 24: def Under (X Y
- 26: def auxiliarySquare (X Y
- 28: theorem Under.of_le {f :
- 31: theorem Under.scale (h :
- 34: theorem Under.trans (h :
- 37: theorem under_tw {c :
- 41: theorem Under.sup (h :
- 44: theorem Under.tendsto (h :
- 47: def Near (X Y
- 49: theorem Near.tw_right (h :
- 51: theorem dsq_le_two_mul_add_and_isMid_iff (hA :
- 76: structure View (β :
- 86: theorem mono (h :
- 89: theorem anti (X :
- 91: theorem integral_above (X :
- 100: theorem integral_below (X :
- 105: theorem le_one (x :
- 107: theorem above (h :
- 110: theorem anti' (X :
- 112: theorem below (h :
- 116: theorem exists_law (h :
- 142: def flag (h :
- 144: theorem flag_apply (h :
- 146: theorem pos_part (h :
- 149: theorem neg_part (h :
- 152: theorem mean_flag (h :
- 157: theorem dsq_tw_eq_norm_sq_add_mean_add_sq (h :
- 164: theorem norm_flag (h :
- 166: theorem tail_le (h :
- 172: theorem d2_le (h :
- 179: theorem opposite (hA :
- 200: theorem cube [CompleteSpace β]

### GaussianModel/Foundations/Cube/Defs.lean

- 13: abbrev Op (A s
- 16: def order (Φ :
- 20: structure Fibre (Φ :

### GaussianModel/Foundations/Cube/Height/ConstantGauge.lean

- 10: def lift (f :
- 12: def lin [Fintype ι]
- 14: theorem lin_apply [Fintype ι]
- 15: theorem lift_mul [Fintype κ]
- 20: def rows [Finite ι]
- 23: instance [Finite κ] :
- 37: theorem of_fromRows (f :
- 41: theorem lin_mem (f :
- 43: theorem dom_map_lin (f :
- 45: theorem dom_one (m :
- 46: theorem up_rows (f :
- 50: theorem tendsto_increment {φ :
- 79: def len (m :
- 82: def cond : GaugeFun
- 85: def sat : GaugeFun
- 87: theorem Rows.exists_of (m :
- 90: def Plain (a :
- 97: theorem isOrder : IsOrder
- 99: theorem le {f :
- 104: theorem len_of (f :
- 108: theorem len_nonneg (m :
- 111: theorem len_mono (l :
- 115: theorem len_submod (m m'
- 121: theorem gauge_cond (C :
- 131: theorem cond_map {a :
- 140: theorem monotone_cond (m n
- 148: theorem gauge_sat (C :
- 157: theorem flat_sat : Flat
- 160: theorem cond_le_sat : cond
- 162: theorem sat_map {a :
- 166: theorem len_up_sup {a b
- 170: theorem sat_rank (f :
- 182: theorem sat_eq_cond {f :
- 196: theorem len_null_sup (z :
- 202: theorem sat_one (m :

### GaussianModel/Foundations/Cube/Height/DefinableSubspaces.lean

- 16: theorem exhaust (m n
- 27: theorem cut_rank (f :
- 43: structure Form where
- 59: def sub : L.Sub
- 60: abbrev im : Form
- 61: abbrev ker : Form
- 62: abbrev prod : Form
- 65: theorem sub_im : (φ.im
- 66: theorem sub_ker : (φ.ker
- 69: theorem sub_prod : (φ.prod
- 75: def gauge : GaugeFun
- 78: theorem gauge_im (m n)
- 83: def IsDefinableSubspace (Y :
- 88: theorem image (h :
- 90: theorem ker (h :
- 92: theorem prod (h :
- 94: theorem const (C :
- 100: def gauge (Y :
- 102: theorem Form.le_gauge {Y :
- 105: theorem gauge_mono {Y Z
- 108: theorem gauge_map {Y :
- 113: theorem flat_gauge {Y :
- 119: abbrev ranks : ConstFun
- 121: def graphMap [DecidableEq ι]
- 124: theorem mul_sh_smul (a :
- 128: theorem lift_fromBlocks (f :
- 135: theorem form_gauge (φ :
- 137: theorem form_rank (φ :
- 149: theorem form_le {φ :
- 160: theorem exists_ge (φ ψ
- 182: theorem isGauge (Y :
- 190: theorem rank (d :
- 197: theorem rank_full (d :
- 201: theorem ne_top (d :
- 206: theorem iInf_le_ker (d :
- 224: theorem graph_le [DecidableEq ι]

### GaussianModel/Foundations/Cube/Height/Defs.lean

- 7: abbrev RealShiftAlgebra (R :
- 9: def sh (R :
- 11: abbrev ConstFun (J Λ
- 15: structure IsLength (O :
- 33: structure Lengths {P :

### GaussianModel/Foundations/Cube/Height/Gauge.lean

- 10: theorem sh_add (a b
- 12: theorem sh_comm (e :
- 15: class IsOrder (O :
- 19: abbrev Row (R :
- 21: def upL (e :
- 26: theorem upL_apply (e :
- 28: def Rows (R :
- 30: instance : SemilatticeSup (Rows
- 31: instance : OrderBot (Rows
- 37: def map (φ :
- 39: def of [Finite ι]
- 41: theorem map_of [Finite μ]
- 45: theorem map_map (φ :
- 49: def up (e :
- 60: def RowsInSpan (O :
- 62: def Dom (m n
- 66: theorem RowsInSpan.of_le (h :
- 68: theorem RowsInSpan.trans (h :
- 70: theorem RowsInSpan.sup (h :
- 71: theorem RowsInSpan.inl (h :
- 72: theorem RowsInSpan.inr (h :
- 73: theorem RowsInSpan.sup_sup (h :
- 74: theorem RowsInSpan.map (h :
- 77: theorem RowsInSpan.up (h :
- 79: theorem RowsInSpan.dom (h :
- 80: theorem Dom.of_le (h :
- 82: theorem Dom.trans (h :
- 83: theorem Dom.sup (h :
- 84: theorem Dom.inl (h :
- 85: theorem Dom.inr (h :
- 86: theorem up_subset {N :
- 88: theorem Dom.up (h :
- 89: theorem dom_up (e :
- 90: theorem Dom.map (h :
- 96: theorem up_le_up {a b
- 102: theorem le_up {e :
- 105: theorem Dom.eventually (h :
- 116: abbrev GaugeFun (R :
- 118: structure IsGauge (O :
- 123: def cut (F :
- 126: theorem cut_le (F :
- 129: theorem le_cut {F :
- 132: def Flat (F :
- 134: theorem Flat.of_le {F :
- 137: theorem Flat.cut {F :
- 144: theorem split (l :
- 147: theorem mono (l :
- 151: theorem congr (l :
- 154: theorem tower (l :
- 157: theorem count (h' :
- 164: theorem map (φ :
- 167: theorem cut (N :
- 177: theorem cut_congr {N :
- 193: theorem antitone_up (m n
- 196: theorem tendsto_cut (m n
- 203: theorem rank_eq (fl :

### GaussianModel/Foundations/Cube/Height/InvariantMean.lean

- 6: theorem exists_mean (h :
- 37: theorem exists_height (Bd :

### GaussianModel/Foundations/Cube/Height/LocalDegrees.lean

- 12: def dg (a :
- 14: theorem shiftDiagonal_eq [DecidableEq ι]
- 21: theorem up_shiftDiagonal (e :
- 25: theorem dg_map_lin_le_of_single_mem {a :
- 32: theorem dg_anti₂ [IsOrder O]
- 38: theorem dom_one_dg (a :
- 43: theorem dg_sum_elim_eq_map_sup_map [DecidableEq ι]
- 50: theorem rows_ofMat_le (f :
- 54: theorem map_fst_graph [DecidableEq ι]
- 58: theorem map_snd_graph [DecidableEq ι]
- 68: def ell (Y :
- 71: def delta (a :
- 77: theorem ell_chain (d :
- 81: theorem ell_split (d :
- 85: theorem ell_sup (l :
- 88: theorem ell_up (d :
- 91: theorem ell_retract [DecidableEq ι]
- 97: theorem ell_const (C :
- 109: theorem delta_sub (d :
- 116: theorem delta_add (d :
- 124: theorem delta_prod (d :
- 141: theorem tendsto_graph [DecidableEq ι]
- 169: theorem det_le (d :
- 195: theorem le_ell_zero (hl :

### GaussianModel/Foundations/Cube/Height/Main.lean

- 12: structure Obj where
- 20: instance Obj.setoid : Setoid
- 26: def Sums := Quotient
- 28: def IsDefinableSubspace.cls {Y :
- 30: instance : Add (Sums
- 33: instance : Zero (Sums
- 35: instance : AddCommMonoid (Sums
- 42: theorem const_elim (C :
- 48: def Bd (Y :
- 50: def vol (D :
- 54: theorem Bd.retract (b :
- 65: theorem Bd.exact (b :
- 82: theorem exists_height : ∃

### GaussianModel/Foundations/Cube/InfinitelyManySites/AdmissibleCoefficients.lean

- 11: def onSite (x :
- 15: def moveIndex (σ :
- 17: theorem onSite_mulVec (x :
- 22: theorem moveIndex_mulVec (σ :
- 25: private theorem ext' {a
- 28: theorem onSite_one (x :
- 29: theorem onSite_add (x :
- 31: theorem onSite_mul (x :
- 35: theorem onSite_comm {x y
- 40: theorem moveIndex_id : moveIndex
- 41: theorem moveIndex_comp (σ τ
- 43: theorem moveIndex_onSite (σ :
- 49: def outside : Subring
- 58: def Adm : Subring
- 70: def coeffs : Coeffs
- 81: def places : (K
- 83: theorem one_le_prod {x :
- 102: def part (p :
- 105: theorem small {a :
- 115: theorem covers : (coeffs
- 121: theorem eventually_onSite (a :
- 129: theorem sizeLe_onSite {a :
- 132: theorem sizeLe_moveIndex (σ :
- 135: def index (σ :
- 140: def finsuppDivisors : Divisors
- 150: def divisor : (Spot
- 152: theorem degree_divisor (D :
- 156: theorem sum_part {D :

### GaussianModel/Foundations/Cube/InfinitelyManySites/CubeAxes.lean

- 12: def corner (Z :
- 14: theorem corner_compl (Z :
- 16: theorem corner_induction (I :
- 35: def vec : (s
- 37: def q (ξ :
- 42: theorem inner_vec (ξ η
- 46: theorem euclid : Euclid
- 54: theorem span : Submodule.span
- 61: theorem pair_q (ξ η)
- 64: theorem q_add : Additive
- 66: theorem q_smul {c :
- 69: theorem q_corner (Z) :
- 71: theorem q_mem {p :
- 77: theorem q_maps (I :
- 95: theorem gate_smul_mem {I g}
- 104: theorem move_q {g :
- 108: theorem tail_edge {Z Z'
- 123: theorem tail_single (x :

### GaussianModel/Foundations/Cube/InfinitelyManySites/DefinableSubspaces.lean

- 11: theorem IsDefinableSubspace.map (d :
- 12: theorem IsDefinableSubspace.ker' (d :
- 14: theorem IsDefinableSubspace.inf (d :
- 19: theorem IsLength.lipschitz {O ℓ}
- 36: theorem Lengths.exists_pre {O :

### GaussianModel/Foundations/Cube/InfinitelyManySites/DegreeLimits.lean

- 9: theorem inf_eq_ker {L :
- 13: theorem comap_eq_ker {L :
- 18: structure PreDegrees (𝒟 :
- 40: theorem integral_zero (f :
- 43: theorem PreDegrees.ht_le {L :
- 54: def Tame (X :
- 57: theorem Tame.of_le {C :
- 60: theorem Tame.top : Tame
- 62: theorem Tame.map (h :
- 66: theorem Tame.ker (h :
- 71: theorem Tame.prod {Y :
- 80: theorem Tame.comap (h :
- 85: def tame : Families
- 92: theorem closed_tame : (tame
- 99: def volume (D :
- 101: def reps : Set
- 103: def HtLe (Y :
- 107: theorem HtLe.of_tendsto (t :
- 112: theorem HtLe.nonneg (h :
- 117: theorem HtLe.top : HtLe
- 119: theorem HtLe.mono {d :
- 123: theorem HtLe.prod {Z :
- 132: theorem HtLe.le (h :
- 134: theorem HtLe.least (h :
- 140: theorem exists_lipschitz (D :
- 147: theorem tendsto_volume (D :
- 159: theorem continuous_volume (D :
- 166: theorem volume_zero (Y :
- 170: theorem HtLe.exact (h :
- 196: theorem HtLe.split (h :
- 199: theorem HtLe.map (h :
- 202: theorem HtLe.ker (h :

### GaussianModel/Foundations/Cube/InfinitelyManySites/FiniteStage.lean

- 14: structure Stage where
- 24: theorem nonempty_stage (F :
- 38: theorem exists_res {α β
- 46: def restrictGate (γ :
- 49: def resPerm (σ :
- 51: theorem res_surjective : Function.Surjective
- 56: theorem restrictGate_apply {γ} (h
- 62: theorem isGate_restrictGate {γ} (h
- 66: theorem resPerm_apply {σ :
- 70: theorem eq_zero_of_neg {L :

### GaussianModel/Foundations/Cube/InfinitelyManySites/FlagLimits.lean

- 8: theorem fourth_le {α :
- 39: theorem exists_flags {I Ξ

### GaussianModel/Foundations/Cube/InfinitelyManySites/Main.lean

- 13: theorem light (ξ :
- 26: theorem tails_le (ξ :
- 38: theorem exists_near {L :
- 47: theorem exists_initialGateStructure : ∃
- 181: theorem exists_initialChargedBitModel_of_fibres (hD :

### GaussianModel/Foundations/Cube/InfinitelyManySites/OperatorLimits.lean

- 7: def IsGraph {L :
- 13: theorem exists_extend [Unbounded (𝒰
- 39: def HasOperatorLimit (a :
- 42: abbrev two (j k
- 44: theorem transfer {α β
- 56: theorem exists_graph {G} (p
- 71: theorem HasOperatorLimit.one : HasOperatorLimit
- 75: theorem HasOperatorLimit.square (ha :
- 84: theorem HasOperatorLimit.mul (ha :
- 87: theorem HasOperatorLimit.eq_one (ha :
- 89: theorem HasOperatorLimit.add (ha :
- 98: theorem HasOperatorLimit.maps (ha :
- 104: theorem HasOperatorLimit.isClosed (ha :

### GaussianModel/Foundations/Cube/Main.lean

- 8: theorem initialChargedBitModelsExist_of_seedClaim (seed :

### GaussianModel/Foundations/Cube/RankSpaces/Basic.lean

- 11: def act (m :
- 16: theorem act_apply (m :
- 27: theorem act_central {z :
- 42: def directSumSubgroup (X :
- 53: def Univ (Λ :
- 55: instance : AddCommGroup (Univ
- 56: instance : Module Λ
- 58: structure Order (Λ :
- 67: def unit : AddSubgroup
- 77: theorem smul_mem {c :
- 83: theorem generic (s :
- 123: def cut (p :
- 126: def span (m :
- 128: def Thick (X :
- 130: def Open (m :
- 135: theorem mem_cut {y} :
- 138: theorem mem_span {y} :
- 140: theorem directSum_cut_eq_cut_fromBlocks : directSumSubgroup
- 145: theorem cut_map [Fintype ι]
- 148: theorem cut_push [Fintype ι]
- 155: theorem cut_pull [Fintype ι]
- 162: theorem Thick.mono (h :
- 164: theorem Thick.both (h :
- 171: theorem Thick.inf (h :
- 174: theorem Thick.thick_directSum (h :
- 177: theorem Thick.comap [Fintype ι]
- 184: theorem open_iff [Fintype ι]
- 193: theorem Open.diag (h :
- 198: theorem open_empty : o.Open

### GaussianModel/Foundations/Cube/RankSpaces/DefinableLattices.lean

- 11: theorem open_rows : o.Open
- 21: theorem Thick.open (h :
- 24: theorem Open.of_mul {a :
- 29: theorem Open.reindex (h :
- 35: theorem thick_push (h :
- 41: theorem thick_pull (h :
- 50: def Def (o :
- 58: theorem span (hf :
- 62: theorem bot : Def
- 65: theorem push (h :
- 71: theorem pull (h :
- 79: theorem one_mem [DecidableEq ι]
- 81: theorem map (h :
- 82: theorem sup (h :
- 83: theorem inf (h :
- 86: theorem finsetSup {α :
- 92: theorem one (h :
- 97: structure Order.IsLat (o :
- 104: theorem span (h :
- 105: theorem push (h :
- 107: theorem pull (h :
- 109: theorem sup (h :
- 110: theorem inf (h :
- 112: theorem isLat_directSum (h :
- 121: theorem form (h :
- 129: structure Measure (o :
- 145: theorem congr {m' :
- 157: theorem split {a :
- 171: theorem form_mono {p' :
- 184: def vol (X :
- 188: theorem vol_cut (h :
- 195: theorem vol_mono (hX :
- 199: theorem _root_.GaussianFoundations.Cube.Space.Order.open_push {p' :
- 203: theorem vol_exact (hX :
- 217: theorem vol_modular (h :
- 220: theorem vol_directSum_eq_add (hX :
- 227: theorem vol_span (h :

### GaussianModel/Foundations/Cube/RankSpaces/RankLattices.lean

- 8: theorem exists_quotient {β :
- 53: theorem exists_rankLattice (O :

### GaussianModel/Foundations/Cube/RingAction.lean

- 9: def act [Fintype κ]
- 12: theorem act_apply [Fintype κ]
- 30: def ofMat (f :
- 37: class Acts (L :
- 42: theorem exists_graph (f :
- 52: def image (f :
- 57: def preimage (f :
- 62: abbrev kernel (f :
- 67: theorem image_image (f :
- 73: def const (c :
- 77: theorem rk_kernel_add_image [Ranked L]

### GaussianModel/Foundations/Cube/Volumes/Basic.lean

- 14: theorem shift_add (e f
- 18: theorem loc_inv (g h
- 21: theorem swap_mul (Z Z'
- 31: theorem shift_comm (e :
- 34: def magnusAuxiliaryRingMap (t :
- 48: theorem small_mono {a :
- 51: theorem small_one {b :
- 56: theorem small_zero (a :
- 61: theorem bounded_zero (Φ :
- 63: theorem small_zero_mul {a :
- 75: structure Orders (O O'
- 82: theorem orders (hv :
- 105: theorem magnification_mem_int {t ε'
- 110: theorem magnification_mem_intLoc {t ε'
- 117: def sized (b :
- 120: theorem magnification_mem_sized (t :
- 127: theorem eventually_sized (hv :
- 136: theorem short_sized {x :
- 147: theorem full_iff [DecidableEq ι]
- 152: theorem full_one : Full
- 154: theorem full_add {m :
- 161: theorem full_sum [DecidableEq ι']
- 169: theorem full_mergeRow (Z :
- 174: instance : Fintype (Gam
- 177: def allGates : Matrix
- 179: theorem exists_sum (x :
- 192: structure Between [DecidableEq ι]
- 197: theorem Orders.between [DecidableEq ι]
- 211: theorem Between.magnusAuxiliaryRingMap [DecidableEq ι]

### GaussianModel/Foundations/Cube/Volumes/Compactness.lean

- 9: theorem continuous_at {Λ :
- 14: theorem τ_le (j) :
- 16: theorem tendsto_τ : Tendsto
- 19: theorem tendsto_slope (d :
- 25: def zoom (j :
- 28: theorem zoom_eq {m :
- 31: theorem zoom_mono (j) {r
- 38: theorem full_rows {m :
- 51: structure Scales : Prop
- 59: def limits : Set
- 63: def volumes : Set
- 66: abbrev volumes₀ := volumes
- 69: theorem scales₀ : Scales
- 73: theorem convex_volumes : Convex
- 86: theorem gates_le : ∃
- 97: theorem between [DecidableEq ι]
- 101: theorem exists_box : ∃
- 123: theorem isCompact : IsCompact
- 128: theorem exists_limit {r :
- 135: theorem exists_max (m :
- 147: theorem isVolume_of_limit {w} (hw
- 194: theorem isVolume {w} (hw

### GaussianModel/Foundations/Cube/Volumes/ConvexDuality.lean

- 10: structure Below (c₀ c
- 15: theorem Below.deriv {c₀ c
- 47: theorem exists_additive (c :
- 86: theorem minimax {V :
- 140: theorem eq_of_mean {P :
- 145: theorem exists_extreme {E I

### GaussianModel/Foundations/Cube/Volumes/Defs.lean

- 10: def locals : Subring
- 13: def shorts : Subring
- 15: def Full {ι κ
- 19: structure IsVolume (O O'
- 36: structure Volumes (Φ :
- 52: def HasVolumes : Prop

### GaussianModel/Foundations/Cube/Volumes/LatticeSquare.lean

- 11: def gap (r :
- 13: def Δ (r :
- 15: theorem IsRank.gap_nonneg (h :
- 17: theorem IsRank.antitone_gap (h :
- 20: theorem IsRank.gap_empty (h :
- 24: theorem IsRank.exists_lattices [Fintype s]
- 44: theorem exists_flag {α :
- 71: theorem IsRank.Δ_symmDiff [Fintype s]

### GaussianModel/Foundations/Cube/Volumes/Main.lean

- 11: theorem scales (hv :
- 15: theorem exists_places (hv :
- 41: theorem exists_above {v} (S
- 66: theorem exists_volAt (hv :
- 107: theorem exists_volumes {A' :
- 145: theorem hasVolumes {K :

### GaussianModel/Foundations/Cube/Volumes/MaximumOfRanks.lean

- 10: theorem eq_exp {φ :
- 26: theorem _root_.GaussianFoundations.Cost.IsComplexityMeasure.mono' {O O'
- 29: theorem exists_isRank {O O'
- 89: def ranks (j :
- 93: abbrev ranks₀ (j :
- 98: theorem convex_ranks (j v
- 111: theorem isComplexityMeasure_zero_place_for_cost (j) :
- 114: theorem cost_one_le_maxRank_one (j) :
- 124: theorem cost_one_le_constant {P :
- 129: theorem exists_rank₀ (j) (m
- 132: def τ (j :
- 134: theorem τ_pos (j) :
- 136: def Tails (C :
- 139: theorem exists_tails : ∃

### GaussianModel/Foundations/Cube/Volumes/Rank.lean

- 10: structure Mx where
- 19: def Cls := Quot
- 21: def cls (m :
- 23: theorem cls_eq {m :
- 29: instance : Zero (Cls
- 31: instance : Add (Cls
- 35: theorem cls_add (m :
- 37: instance : AddCommMonoid (Cls
- 50: theorem cls_sum [d :
- 69: structure Mono (O O'
- 82: theorem le_of_cols {m :
- 89: theorem le {m :
- 95: theorem eq {m :
- 99: def lift : Cls
- 107: structure IsRank (O O'
- 120: def gates (S :
- 126: theorem sum [DecidableEq ι']
- 130: theorem zero : r
- 135: theorem frobenius (f :
- 144: theorem sum_shifts [DecidableEq ι]
- 150: theorem diagonal [DecidableEq ι]
- 154: theorem one_le_mergeRow (Z :
- 157: theorem antitone_mergeRow (Z :
- 163: theorem bounds [DecidableEq ι]
- 189: theorem gates_mono {S T
- 192: theorem gates_image (γ :
- 198: theorem one_le_rank_gate (γ :
- 202: theorem row_union (w :
- 214: theorem gates_union {S T
- 225: theorem allGates_le [Fintype s]

### GaussianModel/Foundations/Cube/Volumes/RiemannSums.lean

- 7: def Under (b g
- 11: theorem Under.mono {b' :
- 14: theorem Under.integrable (h :
- 18: theorem riemann_interval (hg :
- 33: theorem Under.riemann (H :
- 45: theorem exists_riemann (hb :
- 54: theorem isClosed_under : IsClosed
- 59: theorem continuousOn_integral (hb :

### GaussianModel/Foundations/Cube/Volumes/SwapDisplacement.lean

- 12: theorem IsRank.gap_add (h :
- 24: theorem zoom_mergeRow (j r)
- 27: theorem zoom_tail {C} (hC
- 32: theorem insert_eq_symmDiff {x :
- 36: theorem exists_under (Z :
- 62: theorem integrable_gap (h :
- 65: theorem Δ_le_sum (h :
- 70: theorem transfer (h :
- 86: def δ (w :
- 88: theorem δ_zoom (j) (r
- 93: def ratios : Set
- 95: theorem bddAbove_ratios : BddAbove
- 102: theorem Δ_le (h :
- 111: theorem ratios_pos : 0
- 129: theorem eventually_long (hU :
- 143: theorem δ_continuous (Z :
- 158: theorem δ_le (hU :
- 165: theorem δ_symmDiff (hw :
- 173: theorem exists_long (hU :
- 193: theorem volume_tail {C} (hC

### GaussianModel/Foundations/Defs/Code.lean

- 9: structure Primes (Z :
- 17: def Primes.Independent (π :
- 19: structure PrimeDivisors (L :
- 25: structure Code (L :
- 36: def Code.Lipschitz (c :
- 39: def Code.Faithful (c :
- 41: def Primes.Weil (π :
- 44: def Primes.WeilInequality (π :
- 47: class CodesGiveWeil : Prop

### GaussianModel/Foundations/Defs/FactorExchange.lean

- 6: def Class.HasSwaps {L :

### GaussianModel/Foundations/Defs/TensorSubobjectAxioms.lean

- 8: def Site : Type
- 10: instance : Uncountable Site
- 11: instance : DecidableEq Site
- 13: class Sited (L :
- 22: def On [Sited L]
- 30: class Tensor (L :
- 33: structure Divisors where
- 40: instance (𝒟 : Divisors)
- 43: def Mat.Integral {T :
- 46: class Degrees (L :
- 71: abbrev Lin.Div (L :
- 73: def ddeg : L.Div
- 75: def deg (D :
- 77: def SlopesLe (D :
- 80: def lenAt (V :
- 82: def distAt (V :
- 86: structure IsPacking (Φ :
- 92: class Invariant (L :
- 97: class World (L :

### GaussianModel/Foundations/Flag/CompleteLattice.lean

- 9: theorem exists_tendsto [SemilatticeSup ι]
- 20: theorem exists_tendsto_finset_inf (Y :
- 22: theorem exists_lub (Y :
- 24: def glb (Y :
- 25: def lub (Y :
- 27: theorem tendsto_finset_inf_glb (Y :
- 28: theorem tendsto_lub (Y :
- 30: theorem eventually_mem_finset (i :
- 32: theorem glb_le (Y :
- 33: theorem le_lub (Y :
- 37: theorem le_glb (h :
- 38: theorem lub_le (h :
- 40: theorem IsLat.glb (hP :
- 42: theorem IsLat.lub (hP :

### GaussianModel/Foundations/Flag/Defs.lean

- 8: structure Flag.IsLaw (Y :
- 15: structure Flag where
- 22: instance : FunLike (Flag
- 28: theorem antitone (y :
- 31: instance : PartialOrder (Flag
- 33: theorem le_def {y z
- 37: def law : Measure
- 39: theorem isLaw : IsLaw
- 40: instance : IsFiniteMeasure y.law
- 43: theorem memLp : MemLp
- 47: def mean : ℝ
- 49: structure IsJoint (μ :
- 53: def joint : Measure
- 55: def pair : ℝ
- 57: instance : Norm (Flag
- 59: def d2 : ℝ
- 61: def LawSupportedIn (S :
- 63: structure IsLat (P :
- 69: def In (P :
- 72: structure Map where
- 79: instance : FunLike (Map

### GaussianModel/Foundations/Flag/EuclideanFlags.lean

- 10: def Additive {G :
- 16: theorem zero : q
- 20: theorem add_neg : q
- 22: theorem pair_neg : pair
- 30: theorem pair_add : pair
- 36: structure Euclid (v :
- 40: structure Fits (v :
- 45: def ofVector (v :
- 51: theorem pair_single (f :
- 56: theorem fits_step (f :
- 66: theorem span_induction {S :
- 82: theorem exists_fits (f :
- 89: theorem pair_fits (f :
- 99: theorem fits (ξ :
- 104: theorem pair_eq (ξ η
- 105: theorem norm (ξ :
- 106: theorem d2_eq (ξ η
- 109: theorem eq (f :
- 112: theorem single (i) :
- 115: theorem add : Additive
- 119: theorem smul (hc :
- 123: theorem induction {S :
- 128: theorem induction' {p :
- 131: theorem mean (m :
- 134: theorem isIn {P :
- 137: theorem map_eq_self {f :
- 141: theorem map_eq {f :

### GaussianModel/Foundations/Flag/Integrals.lean

- 7: structure Integrates (g :
- 14: theorem add (h :
- 16: theorem sub (h :
- 18: theorem mul (h :
- 19: theorem sum {ι :
- 22: theorem congr (h :
- 23: theorem le (h :
- 24: theorem unique (h :
- 25: theorem ae_eq (h :
- 27: theorem zero : Integrates
- 28: theorem on {S :
- 37: theorem integrates_swap {k :
- 46: theorem integrates_between (mX :
- 53: theorem integrates_layers (mX :
- 65: theorem integral_posPart_sq (mX :
- 77: theorem integral_sq_eq (mX :
- 90: theorem integrates_excess₂ : Integrates
- 94: theorem integrates_excess_shift (a :
- 97: theorem integrates_excess_swap : Integrates
- 100: theorem integrates_rk_sub : Integrates
- 106: theorem integrates_abs : Integrates
- 111: theorem mean_sup : (y
- 114: theorem integral_joint_const (c :
- 117: theorem integral_above (a :
- 121: theorem integral_below (a :
- 126: instance instMetricSpace : MetricSpace
- 134: theorem dist_def : dist
- 135: theorem integrates_dist : Integrates
- 137: theorem dist_eq_inf : dist
- 140: protected theorem dist_of_le {y
- 141: theorem le_shift (h :
- 143: theorem dist_le_of_le_shift {y z
- 147: theorem abs_mean_sub_le : |y.mean
- 150: theorem dist_sq_le : dist
- 157: theorem dist_comp {φ :
- 161: protected theorem dist_smul (h
- 164: def meanOn (Z :
- 166: theorem integrates_restrict (t :
- 173: theorem integrates_meanOn (Z :
- 176: theorem integrates_mean : Integrates
- 179: theorem meanOn_step (t :
- 183: theorem integrates_pair : Integrates
- 198: theorem integrates_covOn (Z :
- 202: theorem integrates_cov : Integrates
- 205: theorem hoeffding : ∫

### GaussianModel/Foundations/Flag/JointLaw.lean

- 10: theorem tendsto_atTop : Tendsto
- 13: theorem tendsto_atBot : Tendsto
- 16: theorem tendsto_left (t :
- 20: theorem tendsto_lt (t :
- 22: theorem tendsto_rk {ι :
- 25: theorem rk_le_top (a :
- 27: theorem in_of_dense {P :
- 30: theorem in_of_ae {P :
- 33: theorem le_of_lt_steps (h :
- 37: theorem le_of_dense (h :
- 42: theorem ext_ae (h :
- 45: theorem law_eq {μ :
- 50: theorem law_Ico {s t
- 53: theorem rectangle {a b
- 57: theorem isJoint : IsJoint
- 70: theorem joint_quadrant (s t
- 72: instance : IsFiniteMeasure (joint
- 78: theorem joint_eq {J :
- 81: theorem joint_eq_map {Ω :
- 101: theorem joint_swap : joint
- 104: theorem joint_self : joint
- 107: theorem integral_fst (f :
- 109: theorem integral_snd (f :
- 111: theorem integral_swap (f :
- 114: theorem ae_fst {P :
- 115: theorem ae_snd {P :
- 117: theorem memLp_fst : MemLp
- 118: theorem memLp_snd : MemLp
- 119: theorem integrable_fst : Integrable
- 120: theorem integrable_snd : Integrable
- 121: theorem integrable_mul : Integrable
- 122: theorem memLp_sub : MemLp
- 123: theorem memLp_add : MemLp
- 129: theorem norm_sq : ‖y‖
- 131: theorem integral_quad {F :
- 141: theorem pair_comm : pair
- 146: theorem d2_sq_eq_integral : d2
- 147: theorem d2_sq : d2
- 148: theorem d2_eq : d2
- 149: theorem d2_comm : d2
- 152: theorem sq_le_of_quad {a b
- 156: theorem abs_pair_le : |pair
- 161: theorem pair_le : pair
- 163: theorem mean_sq_le : y.mean
- 167: theorem abs_norm_sub_le : |‖y‖
- 171: theorem step_le_iff {s t
- 174: theorem le_iff_ae : y
- 181: theorem eq_of_ae (h :
- 185: theorem eq_of_le_of_mean_le (h :
- 193: theorem eq_of_le_pair (h :

### GaussianModel/Foundations/Flag/Limit.lean

- 10: def quadrant (s t
- 12: theorem exists_steps {D :
- 43: theorem tendsto_integral_plane {μ :
- 70: def sqTail (y :
- 75: theorem integrable_sqTail : Integrable
- 76: theorem antitone_sqTail : Antitone
- 78: theorem tendsto_sqTail : Tendsto
- 84: theorem norm_sq_le_sqTail : ‖y‖
- 88: theorem integral_le_sqTail (pos :
- 95: theorem integrable_joint (c :
- 98: theorem integral_outside (r :
- 112: def UnifSq (l :
- 116: theorem eventually (h :
- 119: theorem of_growth {g :
- 124: theorem of_fourth {C :
- 129: theorem add (h :
- 136: theorem opposite (h :
- 142: structure Lim where
- 148: def Lim.Tends (Λ :
- 153: theorem le [l.NeBot] {X
- 156: theorem tame [l.NeBot] {Y
- 165: theorem tends_reg [CompleteSpace β]
- 174: theorem integral_joint {f :
- 187: theorem pair : Tendsto
- 190: theorem dist : Tendsto
- 193: theorem add [l.NeBot] [∀
- 203: theorem integral {f :
- 208: theorem mean : Tendsto
- 209: theorem norm : Tendsto
- 211: theorem integral_le [l.NeBot] {g

### GaussianModel/Foundations/Flag/Map.lean

- 15: theorem inf_le (a b
- 16: theorem le_sup (a b
- 18: theorem bound : ∃
- 27: def ofScale (f :
- 30: def ofRk (f :
- 32: protected def id :
- 34: def comp {γ :
- 45: theorem exists_law_map : ∃
- 53: def map : Flag
- 58: theorem map_map {γ :
- 61: theorem law_map_le : ∃
- 67: theorem integrable_map {g :
- 72: theorem LawSupportedIn.map {S :
- 87: structure Grades (s :
- 95: theorem law : ∑
- 100: theorem integral {g :
- 103: theorem mean : ∑
- 104: theorem norm_sq : ∑
- 106: theorem rk_inf_le (a b
- 109: theorem integrates_meanOn (Z :
- 114: theorem integrates_pair : Integrates
- 119: theorem meanOn_le (Z :
- 122: theorem pair_le : pair
- 125: theorem pair_eq (e :
- 129: theorem d2_sq_le : ∑
- 133: theorem dist_le : ∑
- 141: structure Map.Scales (c :
- 145: structure Map.IsSpec : Prop
- 148: structure Map.IsEmb : Prop
- 155: theorem grades : Grades
- 156: theorem law : (y.map
- 157: theorem integral (g :
- 158: theorem mean : (y.map
- 159: theorem norm_sq : ‖y.map
- 160: theorem pair_le : c
- 161: theorem d2_sq_le : d2
- 162: theorem dist_le : dist
- 164: theorem sup {a b
- 171: theorem joint_eq : joint
- 173: theorem pair_eq : pair
- 174: theorem d2_sq_eq : d2
- 175: theorem dist_eq : dist
- 183: theorem scales : f.Scales
- 184: theorem law : (y.map
- 185: theorem mean : (y.map
- 186: theorem norm : ‖y.map
- 187: theorem pair_le : pair
- 188: theorem d2_le : d2
- 189: theorem dist_le : dist
- 194: theorem joint_eq : joint
- 195: theorem pair_eq : pair
- 196: theorem d2_eq : d2
- 197: theorem dist_eq : dist
- 205: theorem sup (a b
- 206: theorem joint : joint
- 207: theorem pair : pair
- 208: theorem d2 : d2
- 209: theorem dist : dist
- 210: theorem meanOn (Z :
- 211: theorem map_inj {y z

### GaussianModel/Foundations/Flag/MonotoneFunctions.lean

- 9: def ofVar {Ω :
- 15: theorem law_ofVar {Ω :
- 19: structure Score (φ :
- 26: theorem of_continuous (m :
- 29: theorem of_lipschitz {K} (m
- 32: theorem id : Score
- 33: theorem const (c :
- 34: theorem add (c :
- 35: theorem mul (h :
- 36: protected theorem max (c
- 37: protected theorem min (c
- 39: theorem floor : Score
- 43: theorem cases (h :
- 49: theorem comp (h :
- 55: theorem memLp (h :
- 62: def on (U :
- 68: theorem on_mono (h :
- 75: def comp (φ :
- 82: theorem comp_eq_on (t :
- 83: theorem comp_apply (e :
- 84: theorem comp_apply_top (e :
- 85: theorem comp_apply_bot (e :
- 86: theorem law_comp : (y.comp
- 88: theorem comp_le_comp (l :
- 90: theorem comp_comp : (y.comp
- 93: theorem comp_mono {y z
- 96: theorem joint_comp : joint
- 100: theorem integral_comp (f :
- 103: theorem integral_joint_comp (f :
- 107: theorem integral_joint_comp_self (f :
- 112: theorem mean_comp : (y.comp
- 113: theorem norm_comp_sq : ‖y.comp
- 114: theorem pair_comp : pair
- 116: theorem d2_comp_sq : d2
- 121: def ind (Y :
- 130: theorem ind_apply (Y :
- 132: def const (c :
- 134: theorem const_apply (c t
- 137: instance instZero : Zero
- 140: protected theorem zero_apply (t
- 142: def shift (c :
- 144: instance : SMul ℝ
- 146: theorem smul_def (c :
- 147: theorem smul_eq (h :
- 149: protected theorem smul_apply (h
- 155: theorem const_comp (h :
- 157: protected theorem smul_smul {d
- 159: theorem smul_shift (h :
- 165: theorem mean_smul (h :
- 175: theorem pair_shift_left (c :
- 176: theorem pair_shift_right (c :
- 177: theorem pair_smul_left (h :
- 178: theorem pair_smul_right (h :
- 180: theorem norm_shift_sq (c :
- 182: protected theorem norm_smul (h
- 185: theorem d2_smul (h :
- 189: instance : Lattice (Flag
- 201: theorem law_inf : (y
- 202: theorem law_sup : (y
- 206: theorem In.comp (H :
- 208: theorem In.shift (H :
- 209: theorem In.smul (H :
- 210: theorem In.inf (H :
- 211: theorem In.sup (H :
- 212: theorem IsLat.ind (hP :
- 213: theorem IsLat.const (hP :
- 214: theorem IsLat.zero (hP :

### GaussianModel/Foundations/Flag/Steps.lean

- 9: def tails (Y :
- 11: theorem tails_nonneg (Y :
- 13: theorem tails_eq {μ :
- 17: structure Tame (Y :
- 21: theorem sum_tails_le (y :
- 38: theorem of_le (anti :
- 41: theorem of_bounded (anti :
- 46: theorem of_exp (anti :
- 49: theorem of_sub (anti :
- 57: theorem exists_law (h :
- 84: def ofSteps (Y :
- 88: def Near (Y Z
- 90: theorem Near.ae (h :
- 99: theorem Near.le {y :
- 100: theorem Near.eq {y z
- 101: theorem Near.isIn {y :
- 106: theorem exists_leftLim (h :
- 109: theorem tendsto_leftLim (h :
- 111: theorem tendsto_rightLim (h :
- 114: theorem near_leftLim (h :
- 118: theorem near_rightLim (h :
- 122: theorem antitone_leftLim (h :
- 126: def reg (Y :
- 134: theorem near_reg (h :
- 135: theorem le_reg (h :
- 136: theorem reg_le (h :
- 137: theorem reg_ae (h :
- 138: theorem tendsto_reg (h :

### GaussianModel/Foundations/Flag/Subquotient.lean

- 15: instance : PartialOrder (Between
- 17: instance : Lattice (Between
- 27: instance : BoundedOrder (Between
- 33: theorem le_def {X Y
- 39: instance : RankLattice (Between
- 45: theorem rk_def (X :
- 46: theorem isometry : Isometry
- 48: instance instCompleteSpace [CompleteSpace α]
- 54: theorem rk_induced (A B
- 57: def Map.ofQuot (f :
- 65: def induce (A B
- 70: theorem rk_induce {A B
- 72: theorem induce_bot_inf (B X
- 74: structure Map.IsQuot (f :
- 80: theorem isQuot_induce {A B
- 83: theorem mean_map_eq {f :
- 89: theorem mean_induce {A B
- 92: theorem grades_chain {W :
- 99: theorem le_meanOn_add (Z :
- 103: theorem Map.IsQuot.map_add [CompleteSpace β]
- 115: theorem integrates_pair_add : Integrates
- 119: theorem le_pair_add_left : pair
- 122: theorem le_pair_add_right : pair
- 124: theorem quadrilateral_add (a b
- 129: theorem pair_add_self : pair
- 136: theorem d2_add_le : d2
- 143: theorem pair_add_pair_nonpos (h :
- 144: theorem meanOn_add_meanOn_nonpos (h :

### GaussianModel/Foundations/Flag/Sum.lean

- 10: theorem joint_finsetInf (c :
- 30: theorem joint_finsetSup (c :
- 51: theorem joint_real_le_add_eq_rk_glb (c :
- 60: instance instAdd : Add
- 63: protected theorem add_apply (c
- 65: theorem law_add : (y
- 66: theorem rk_add (c :
- 68: theorem inf_le_add {a b
- 71: theorem add_le_sup {a b
- 77: theorem le_add_iff : w
- 81: theorem add_le_iff : y
- 94: theorem integral_law_add (f :
- 98: protected theorem norm_add_sq :
- 100: protected theorem norm_add_le :
- 104: theorem add_eq (h :
- 107: instance : AddCommMagma (Flag
- 110: instance : AddLeftMono (Flag
- 111: instance : AddRightMono (Flag
- 116: instance : AddZeroClass (Flag
- 120: theorem shift_add (c :
- 122: theorem add_shift (c :
- 124: protected theorem smul_add (h
- 129: theorem comp_add_comp {φ ψ
- 137: protected theorem add_smul {d
- 140: theorem add_self : y
- 142: theorem dist_add_le (y y'
- 147: theorem In.add {P :
- 153: theorem le_map_add (h :
- 156: theorem map_add_le (h :
- 159: theorem Map.Scales.map_add (h :
- 162: theorem Map.IsEmb.map_add (h :
- 168: theorem add_eq_zero_iff_ae : y
- 173: theorem add_eq_zero_iff_pair : y
- 175: theorem add_nonpos_iff : y
- 178: theorem add_nonneg_iff : 0
- 183: theorem add_eq_zero_iff_steps : y
- 186: theorem law_opposite (h :
- 190: theorem integral_opposite (h :
- 192: theorem mean_opposite (h :
- 193: theorem norm_opposite (h :
- 194: theorem pair_opposite (h :

### GaussianModel/Foundations/Flag/Tails.lean

- 8: theorem tendsto_real {ι :
- 13: theorem eventually_le_iff (t x
- 21: theorem tail_atTop : Tendsto
- 25: theorem tail_atBot : Tendsto
- 28: theorem tail_left (t :
- 31: theorem ext_tail (ν :
- 36: theorem exists_tail {F :
- 47: theorem exists_tail_le (μ :
- 64: theorem le_of_tail (ν μ
- 72: theorem exists_var (P :
- 96: theorem exists_plane (μ :
- 144: theorem quadrant_atBot (J :
- 149: theorem ext_quadrant (J K

### GaussianModel/Foundations/Flag/TriangleInequality.lean

- 8: def Compl := UniformSpace.Completion
- 13: theorem uniform {f :
- 17: def join : Completion
- 18: def meet : Completion
- 19: def rank : Completion
- 31: theorem laws (a b
- 37: theorem ranks (a b
- 43: instance : Lattice (Compl
- 46: instance : BoundedOrder (Compl
- 52: instance : RankLattice (Compl
- 60: instance instCompleteSpace : CompleteSpace
- 63: def emb : Map
- 64: theorem isEmb : (emb
- 70: theorem gram_nonneg {a b
- 87: theorem abs_pair_sub_le : |pair
- 92: theorem d2_triangle : d2
- 104: theorem abs_d2_sub_le : |d2
- 107: theorem quadrilateral (a b
- 115: theorem abs_meanOn_le (Z :
- 116: theorem abs_meanOn_sub_le (Y Z

### GaussianModel/Foundations/Flow/Defs.lean

- 7: structure Flow : Type
- 26: instance : CoeSort Flow
- 33: theorem dist_mul_mul_le (a b
- 36: instance : IsUniformGroup Z
- 45: instance : IsTopologicalGroup Z
- 47: def posHom : Z
- 49: def realHom : Multiplicative
- 60: theorem real_neg (t :
- 61: theorem real_sub (s t
- 62: theorem real_nat_mul (n :
- 65: theorem lipschitz_pos : LipschitzWith
- 66: theorem isometry_real : Isometry
- 70: def exp (z :
- 72: theorem exp_pos (z :
- 79: def ker : Subgroup
- 82: instance : Z.ker.Normal :=
- 83: instance : CompactSpace Z.ker
- 85: def phase : Z
- 88: theorem phase_apply (z :
- 95: def Lie : Prop
- 97: structure Hom (Z Z'
- 105: instance : FunLike (Hom
- 109: instance : MonoidHomClass (Hom
- 113: instance : ContinuousMapClass (Hom
- 118: theorem surjective : Function.Surjective
- 124: def id : Hom
- 126: def comp (g :

### GaussianModel/Foundations/Flow/HaarVolume.lean

- 10: theorem isCompact_preimage_pos {s :
- 14: theorem isCompact_setOf_pos_mem_Icc (a b
- 16: theorem isProperMap_pos : IsProperMap
- 19: def unitSlab : TopologicalSpace.PositiveCompacts
- 23: instance : MeasurableSpace Z
- 24: instance : BorelSpace Z
- 25: instance : MeasureSpace Z
- 26: instance : IsHaarMeasure (volume
- 31: theorem measurePreserving_pos : MeasurePreserving
- 44: theorem volume_preimage_pos {s :
- 47: theorem volume_setOf_pos_mem_Ico (a b
- 50: theorem volume_pos_mem_Icc (a b
- 53: theorem volume_pos_mem_Ico_zero_one : volume
- 55: theorem eq_smul_volume (μ :
- 59: theorem eq_volume (μ :
- 64: private theorem preserving {X
- 68: instance : IsMulRightInvariant (volume
- 72: instance : IsInvInvariant (volume
- 76: instance : NullSingletonClass (volume
- 82: theorem measurePreserving : MeasurePreserving
- 87: theorem isProperMap : IsProperMap
- 90: theorem isOpenMap : IsOpenMap
- 92: theorem isOpenQuotientMap : IsOpenQuotientMap
- 94: theorem uniformContinuous : UniformContinuous

### GaussianModel/Foundations/LinearAlgebra/Basic.lean

- 7: structure Mat (ι κ
- 12: def app (f :
- 17: theorem app_natural (f :
- 20: def of (F :
- 29: def comp (g :
- 34: def pull (e :
- 38: abbrev fst : Mat
- 39: abbrev snd : Mat
- 41: def pair (f :
- 46: instance instOne : One
- 47: instance instZero : Zero
- 48: instance instAdd : Add
- 49: instance instNeg : Neg
- 50: instance instSub : Sub
- 58: abbrev inl : Mat
- 59: abbrev inr : Mat
- 61: def extend (e :
- 68: structure Lin where
- 79: structure Lin.Sub (L :
- 86: instance : SetLike (L.Sub
- 90: instance : PartialOrder (L.Sub
- 92: instance : AddSubgroupClass (L.Sub
- 104: def map (f :
- 106: def comap (f :
- 111: theorem _root_.GaussianFoundations.sup_eq_map (X Y
- 117: instance : Lattice (L.Sub
- 127: instance : BoundedOrder (L.Sub
- 136: theorem mem_sup : x
- 140: instance instIsModularLattice : IsModularLattice
- 146: def inter (X :
- 150: abbrev ker (f :
- 152: def reindex (e :
- 154: def prod (X :
- 156: def pi (X :
- 158: def sigma {ι :
- 161: def left (κ :
- 163: def right (ι :
- 165: def pow (ι :
- 167: def tens (X :
- 180: theorem gc (f :
- 182: theorem map_le_iff {f :
- 185: theorem map_sup (f :
- 186: theorem comap_inf (f :
- 191: theorem map_map (f :
- 192: theorem comap_comap (f :
- 194: theorem map_inf_comap (f :
- 196: theorem comap_map (f :
- 199: theorem sup_eq_map (X Y
- 202: structure _root_.GaussianFoundations.Mat.IsSum {κ :
- 206: theorem _root_.GaussianFoundations.Mat.isSum_pull {κ :

### GaussianModel/Foundations/LinearAlgebra/Homomorphisms.lean

- 8: structure Class (L :
- 15: instance : CoeFun (Class
- 20: theorem bot : P
- 22: theorem prod {Y :
- 23: theorem sup (h :
- 24: theorem finsetInf {β :
- 26: theorem finsetSup {β :
- 28: theorem inter {X :
- 29: theorem reindex {e :
- 30: theorem pi {X :
- 31: theorem sigma {ι :
- 32: theorem left (h :
- 33: theorem right (h :
- 34: theorem pow {Q :
- 35: theorem tens {Y :
- 37: instance : Preorder (Class
- 42: def Closed [Ranked L]
- 52: structure Lax (L L'
- 58: instance : CoeFun (Lax
- 65: theorem map_le (f :
- 66: theorem comap_le (f :
- 67: theorem inf_le : φ
- 68: theorem sup_le : φ
- 70: theorem map_sum {κ :
- 102: def comp (ψ :
- 108: structure Hom (L L'
- 112: instance : CoeFun (Hom
- 118: def mk' (F :
- 138: def id (L :
- 139: def comp (ψ :
- 148: structure Spec (L L'
- 151: instance : CoeFun (Spec
- 154: theorem Spec.excess_spec_le (φ :
- 156: theorem Spec.dist_le (φ :
- 159: structure Emb (L L'
- 162: instance : CoeFun (Emb
- 170: theorem isometry : Isometry
- 175: def toSpec : Spec
- 176: def id (L :
- 177: def comp (ψ :

### GaussianModel/Foundations/LinearAlgebra/Lattice.lean

- 6: class RankLattice (α :
- 19: theorem eq_of_le_of_rk_le (h :
- 21: theorem rk_sup_le (a b
- 23: def exc (a b
- 25: theorem excess_eq_rank_sub_rank_inf₂ (a b
- 27: theorem excess_le_rk₂ (a b
- 28: theorem excess_of_ge₂ (h :
- 29: theorem excess_swap₂ (a b
- 30: theorem rk_le_rk_add_excess (a b
- 41: theorem excess_triangle₄ (a b
- 46: theorem excess_sup_right_le (a b
- 50: theorem excess_inf_right_le (a b
- 54: theorem excess_sup_sup (a b
- 57: theorem excess_inf_inf (a b
- 60: theorem excess_sup_le₂ (a b
- 61: theorem excess_inf_le₂ (a b
- 63: instance (priority := 50)
- 71: theorem dist_eq_excess_add_excess (a b
- 72: theorem dist_eq_rk (a b
- 73: theorem dist_eq_two_mul_excess (a b
- 74: theorem dist_of_le (h :
- 75: theorem excess_le_dist₂ (a b
- 77: theorem abs_rk_sub_le (a b
- 80: theorem dist_sup_sup (a b
- 83: theorem dist_inf_inf (a b
- 86: theorem lipschitz_rk : LipschitzWith
- 89: private theorem continuous_two {f
- 94: instance (priority := 50)
- 101: instance (priority := 50)
- 104: theorem RankLattice.isModular : IsModularLattice

### GaussianModel/Foundations/LinearAlgebra/Rank.lean

- 8: class Ranked (L :
- 18: theorem rank_bot : rank
- 20: theorem rank_map {f :
- 25: theorem rank_prod (X :
- 33: instance : RankLattice (L.Sub
- 47: theorem rk_exact (f :
- 48: theorem rk_map_le (f :
- 49: theorem rk_map_eq {f :
- 52: theorem Lin.Sub.reindex_eq_map {L :
- 86: theorem rk_le_card (X :
- 87: theorem rk_le_one (X :
- 89: theorem rk_comap (f :
- 95: theorem excess_map_le₃ (f :
- 99: theorem excess_comap_le₄ (f :
- 104: theorem dist_map_le (f :
- 105: theorem dist_comap_le (f :
- 112: class Complete (L :

### GaussianModel/Foundations/PlanarCrossing/ApproximateSpans.lean

- 10: lemma Near.of_small (h :
- 12: lemma Near.of_mem (hε :
- 15: lemma Near.mono (h :
- 19: lemma Near.add (h :
- 26: lemma Near.smul (h :
- 32: lemma near_iff : Near
- 38: lemma Near.mem {Z :
- 41: lemma mem_nearSpan (hε :
- 43: lemma span_le_nearSpan (hε :
- 46: lemma nearSpan_mono (hε :
- 49: lemma nearSpan_comp (φ :
- 59: lemma ratCast_mem_nearSpan [CharZero K]
- 67: lemma ofInt_mem_nearSpan [CharZero K]
- 70: lemma Rounds.mono (h :
- 73: lemma Rounds.smul (h :
- 75: lemma Rounds.add (h :
- 82: lemma Rounds.sum {s :
- 91: lemma Near.rounds {Z :
- 97: theorem rounds_of_mem [Fintype ι]
- 106: theorem ofInt_mem_of_rounds [Finite ι]
- 131: theorem mem_of_rounds [Finite ι]
- 142: theorem nearSpan_le_of_rounds [Finite ι]
- 154: theorem nearSpan_trans [Fintype ι]
- 160: theorem nearSpan_eq_small (hε :
- 180: theorem nearSpan_map [Fintype ι]
- 199: theorem nearSpan_reindex (f :
- 207: theorem nearSpan_tensor {𝓖 :

### GaussianModel/Foundations/PlanarCrossing/Circuit/Arithmetic.lean

- 9: lemma Easy.limit {s :
- 39: lemma Easy.loop {B :
- 51: lemma Easy.iterate (s :
- 57: lemma Tame.pow (h :
- 62: lemma Easy.sum_range (hq :
- 72: lemma Easy.mul (ha :
- 80: lemma Easy.div (ha :
- 99: lemma Easy.mod (ha :
- 102: lemma Test.dvd (ha :
- 105: lemma Easy.pow (ha :
- 110: lemma Easy.shiftLeft (ha :
- 113: lemma Easy.shiftRight (ha :
- 116: lemma Short.add (hq :
- 117: lemma Short.mul (hq :
- 118: lemma Short.pow (k :
- 119: lemma Short.sub (hq :
- 120: lemma Short.min (ha :
- 121: lemma Short.max (hq :
- 123: lemma Short.div (hq :
- 126: lemma Short.mod (hq :
- 129: lemma Easy.guard (f :
- 134: lemma Easy.cases (f :
- 137: structure Few (S :
- 141: lemma Few.weaken {S :
- 147: lemma Few.range (hq :
- 150: lemma Few.Ico (ha :
- 153: lemma Few.filter {d :
- 157: lemma Test.exists_mem (h :
- 160: lemma Test.forall_mem (h :
- 163: lemma Test.mem (h :
- 166: lemma Easy.sum (h :
- 171: lemma Short.card (h :
- 176: lemma Easy.sup (h :

### GaussianModel/Foundations/PlanarCrossing/Circuit/Frame.lean

- 11: def Says (X a
- 14: def NodeAcceptsInput (X a
- 19: def expo (X a
- 21: def parity (a f
- 25: def legNumber (x :
- 28: lemma legNumber_mod (y :
- 35: lemma ribbon_place {r p
- 41: lemma testBit_legNumber_eq_setting (y :
- 47: lemma legNumber_other (y :
- 54: lemma sum_bits (a w
- 60: def nodeWeight (X a
- 63: lemma sum_settings (hh :
- 94: lemma sum_nodeWeight (hh :

### GaussianModel/Foundations/PlanarCrossing/Circuit/Grid.lean

- 10: lemma circuit_scopes (h :
- 31: lemma circuit_plane [Fintype ι]

### GaussianModel/Foundations/PlanarCrossing/Circuit/Logic.lean

- 7: lemma Test.not (h :
- 8: lemma Test.and (h :
- 9: lemma Test.or (h :
- 10: lemma Test.imp (h :
- 11: lemma Test.iff (h :
- 13: lemma Test.ite {d :
- 17: lemma Test.decide {d :
- 20: lemma Test.test_bool_not (h :
- 22: lemma Test.band (h :
- 25: lemma Test.borel₂ (h :
- 28: lemma Test.bool_eq (h :
- 31: lemma Test.bxor (h :
- 34: lemma Test.beq {α :
- 37: lemma Test.bool_id (h :
- 39: lemma Test.exists_of_tame {P :
- 42: lemma lt_size_of_testBit {a j
- 44: lemma Easy.bit_fixed (ha :
- 48: lemma Easy.up (ha :
- 49: lemma Short.up (ha :
- 50: lemma Test.up (h :
- 52: lemma Easy.bit (ha :
- 54: lemma Easy.of_bits {T :
- 61: lemma Easy.fixed (ha :
- 66: lemma Short.fixed (ha :
- 69: lemma Short.const (c :
- 70: lemma Easy.const (c :
- 71: lemma Short.snd {π :
- 72: lemma Short.idx : Short
- 73: lemma Short.of_le (ha :
- 75: lemma Easy.val {π :
- 84: lemma lt_size_of_ne {a b
- 89: lemma Test.eq (ha :
- 94: lemma Test.cases {P :
- 98: lemma Test.testBit (ha :
- 102: lemma Test.lt (ha :
- 115: lemma Test.le (ha :
- 117: lemma Test.exists_lt {P :
- 121: lemma Test.exists_le {P :
- 125: lemma Test.forall_lt {P :
- 128: lemma Test.forall_le {P :
- 131: lemma Easy.of_two {T :
- 136: lemma Easy.ite {d :
- 140: lemma Short.ite {d :
- 144: lemma Short.toNat (h :
- 147: lemma Easy.xor (ha :
- 150: lemma Easy.land (ha :
- 153: lemma Easy.lor (ha :
- 156: lemma Easy.min (ha :
- 157: lemma Easy.max (ha :
- 159: lemma Easy.mod_two_pow (ha :
- 162: lemma Easy.compl (ha :
- 167: lemma Easy.add (ha :
- 177: lemma Short.of_graph (hq :
- 185: lemma Short.size (ha :
- 194: lemma Easy.sub (ha :
- 202: lemma Easy.div_two_pow (ha :
- 206: lemma Easy.mul_two_pow (ha :

### GaussianModel/Foundations/PlanarCrossing/Circuit/Main.lean

- 12: lemma fast_plane {h n
- 44: def Accepts (M :
- 48: private structure Node (K
- 56: private lemma fast_accepts (K
- 72: def tagCounter (e s
- 74: lemma tagCounter_nonneg (e s
- 76: lemma sum_accepts {M :
- 97: theorem machineClaim (hD :

### GaussianModel/Foundations/PlanarCrossing/Circuit/Part01.lean

- 9: structure IsPar (h n
- 14: lemma IsPar.weaken {π :
- 17: lemma IsPar.short (hP :
- 20: lemma IsPar.short_h (hP :
- 22: lemma Easy.of_fixed (ha :
- 25: lemma IsPar.easy (hP :
- 28: lemma IsPar.lookup (hP :
- 39: lemma IsPar.table (hP :
- 58: lemma IsPar.call (hP :
- 95: lemma IsPar.call₂ (hP :
- 98: lemma IsPar.call₁ (hP :
- 101: lemma Test.of_toNat {u :
- 104: theorem eventually_fast (h n
- 126: lemma Easy.drop {f :
- 128: lemma Easy.drop' {f :
- 130: lemma Short.drop {f :
- 132: lemma Short.drop' {f :
- 134: lemma Test.drop {f :
- 136: lemma Test.drop' {f :
- 138: lemma Few.drop {f :
- 140: lemma Few.drop' {f :
- 142: lemma Fixed.drop {f :
- 144: lemma Fixed.drop' {f :
- 146: lemma IsPar.drop {f :
- 148: lemma IsPar.drop' {f :
- 193: private structure Par where
- 199: private def entry (w
- 202: private noncomputable def tot
- 206: private lemma easy_entry (hc
- 209: private lemma easy_tot {P

### GaussianModel/Foundations/PlanarCrossing/Circuit/PlaneNetworks.lean

- 10: def legOnlyVertex (ls :
- 12: lemma paired_legOnlyVertex {ls ls'
- 27: lemma eq_one_of_paired {ls :
- 31: lemma turns_append {W :
- 37: def single (b :
- 43: lemma single_map (R :
- 46: lemma isDisc_legOnlyVertex (hb :
- 68: lemma single_good (hb :
- 72: lemma single_tight (hb :
- 80: lemma single_contraction {A :
- 115: lemma weight_sum {ι :
- 125: lemma kit_of_planes (hD :

### GaussianModel/Foundations/PlanarCrossing/Circuit/PropertyCircuits.lean

- 9: def Has (n :
- 16: lemma Has.empty : Has
- 18: lemma Has.mono (h :
- 26: lemma Has.subset (h :
- 29: lemma Has.input (h :
- 36: lemma Has.gate (h :
- 56: lemma Has.subst {inp' :
- 84: lemma Has.union (h :
- 89: class Ctx (Ω :
- 101: instance : Ctx (Ω
- 109: structure With (Ω :
- 113: instance : Ctx (With
- 121: def dom (ω₀ :
- 123: def Joint (A :
- 125: def Test (P :
- 127: def Tame (q :
- 129: def bits (f :
- 131: structure Easy (f :
- 135: structure Short (q :
- 139: structure Fixed (f :
- 142: structure Proj (π :
- 148: lemma Proj.id : Proj
- 150: lemma Proj.fst {π :
- 153: lemma Proj.old {π :
- 156: lemma Proj.pair {Ω'' :
- 161: lemma Fixed.const (c :
- 163: lemma Fixed.app {f :
- 166: lemma Fixed.comp (f :
- 168: lemma Fixed.snd {π :
- 172: lemma Fixed.weaken {f :
- 175: lemma Tame.weaken {f :
- 178: lemma Joint.weaken {A :
- 183: lemma Test.weaken {P :
- 187: lemma Easy.weaken {f :
- 190: lemma Short.weaken {f :
- 193: lemma pow_add_pow_le {L :
- 198: lemma Tame.of_le (h :
- 200: lemma Tame.const (c :
- 203: lemma Tame.add : Tame
- 206: lemma Tame.mul : Tame
- 209: lemma Tame.snd {π :
- 212: lemma Joint.subset {A B
- 215: lemma Test.congr (h :
- 217: lemma Easy.congr (h :
- 219: lemma Short.congr (h :
- 221: lemma Test.fixed (h :
- 225: lemma Test.const (c :
- 227: lemma Test.binary (op :
- 236: lemma Joint.range {P :

### GaussianModel/Foundations/PlanarCrossing/Compression/Diagonal.lean

- 10: lemma fast_mono {f} (H
- 15: lemma system_mono {S :
- 21: theorem exists_small_agreeing_with_system (hR :
- 58: theorem claim_of (hR :

### GaussianModel/Foundations/PlanarCrossing/Compression/Digits.lean

- 11: def push (a b
- 18: lemma push_add (a b
- 22: lemma push_zero : push
- 24: lemma smul_push (n :
- 28: lemma sum_map_push (R :
- 35: lemma sum_push (s :
- 38: lemma push_nonneg {a b
- 43: def tagCount (τ :
- 45: lemma two_zpow_sum (s :
- 50: lemma zpow_mem_bot {a :
- 53: structure Digits {s :
- 58: lemma agree_prod [Fintype ι]
- 134: lemma agree_multiset {s :
- 144: lemma agree_frame {S :

### GaussianModel/Foundations/PlanarCrossing/Compression/FrameSums.lean

- 11: lemma Agree.mono {ε ε'
- 13: lemma Agree.refl (a :
- 15: lemma Agree.add {ε ε'
- 21: lemma Agree.trans {ε ε'
- 24: lemma Agree.sum {s :
- 32: lemma finite_card_le [Finite T]
- 35: lemma expand_diagram {S :
- 61: def frameSum [CommSemiring A]
- 64: lemma frameSum_eq [CommSemiring A]
- 71: def eval (c :
- 76: lemma prod_map_mono (R :
- 81: lemma prod_mono (s :
- 83: lemma sum_map_sum {ι M
- 87: lemma sum_tally (P :
- 91: lemma value_eq {P :
- 100: lemma sum_pow_card_le [Fintype T]
- 112: lemma frameSum_const_le {S :

### GaussianModel/Foundations/PlanarCrossing/Compression/InductionStep.lean

- 12: lemma fits_mono (hP :
- 22: lemma push_le {a b
- 30: lemma push_eq_zero {a b
- 35: lemma exists_sized {V :
- 55: lemma card_counts (hP :
- 70: lemma exists_digits (hT :
- 105: lemma card_expand (S :
- 111: lemma sum_map_apply (R :
- 114: lemma core (hT :
- 265: theorem roundClaim (hT :

### GaussianModel/Foundations/PlanarCrossing/Compression/Main.lean

- 7: lemma size_mono {P :
- 10: lemma size_of_fits {P :
- 13: lemma eventually_le_two_pow (K k
- 19: theorem compress (H :

### GaussianModel/Foundations/PlanarCrossing/CompressionStatements.lean

- 11: def Below (m ℓ
- 13: inductive Plane (m :
- 24: def assign {ℓ q
- 27: def GridClaim : Prop
- 33: def IsPatch (m Q
- 38: structure Term where
- 46: def Term.value (τ :
- 48: def TreesClaim : Prop
- 56: def rename (f :
- 58: def LabelledPlaneGraphStatement : Prop
- 69: def DivisionClaim : Prop
- 77: def ContractClaim : Prop
- 81: def CutClaim : Prop
- 93: def DrawClaim : Prop
- 105: def RoundClaim : Prop

### GaussianModel/Foundations/PlanarCrossing/Cut/Count.lean

- 11: lemma eq_of_piece {K :
- 20: def both (x :
- 22: lemma word_both (x) (u
- 25: lemma tag_both (x) (u
- 28: def strip : List
- 30: lemma strip_word (x) (u
- 34: lemma word_rename (x) (u
- 38: lemma disc_strip {x} {G
- 55: abbrev Filled (A :
- 60: def piece (a :
- 62: lemma piece_mem (a :
- 64: lemma pieces_mem (K :
- 67: def tiles (K :
- 71: structure Local (y :
- 76: structure Over (y :
- 82: lemma Local.piece_eq {a :
- 85: lemma Over.join_eq (h :
- 89: lemma Over.tile (h :
- 94: lemma Over.tiles_eq (h :
- 98: lemma Over.tiles_paired (h :
- 102: lemma Over.diagram (h :
- 112: lemma exists_over (hD :
- 165: lemma exists_local (h2 :
- 190: lemma exists_locals (h2 :
- 205: lemma Over.unique (h :
- 239: theorem bijOn_tiles (h2 :

### GaussianModel/Foundations/PlanarCrossing/Cut/Main.lean

- 11: lemma prod_mono {α :
- 16: theorem PlaneGluingFamily.total_eq (A :
- 54: lemma exists_code (P :
- 90: theorem cutClaim (names :

### GaussianModel/Foundations/PlanarCrossing/Cut/Relabelling.lean

- 9: def relabel (f :
- 11: lemma rename_eq (f :
- 13: lemma relabel_relabel (f :
- 16: lemma relabel_eq_iff {f g
- 19: lemma relabel_eq_self {f :
- 22: lemma allPorts_relabel (f :
- 26: lemma relabel_rim_eq_rim_map (a :
- 29: lemma paired_relabel (f :
- 34: lemma paired_rim_map_relabel (a :
- 38: lemma paired_rename (f :
- 42: lemma mem_any {G :
- 46: lemma inner_any {ls} {G
- 50: lemma leg_mem {ls} {G
- 53: lemma exists_factor [Nonempty X]
- 65: lemma rename_id (v :
- 67: lemma turns_relabel (f :
- 73: lemma disc_relabel {ls :
- 111: lemma disc_of_rename {ls :
- 135: lemma eq_of_mem_of_nodup_allPorts {R :
- 143: lemma nodup_of_ports {G :
- 150: lemma paired_loose {p G
- 161: lemma replace_all {Pr :
- 172: lemma paired_join {bd :
- 176: lemma glue {ι :

### GaussianModel/Foundations/PlanarCrossing/Cut/Shapes.lean

- 12: def word (y :
- 14: def tag (y :
- 16: lemma word_eq_iff {y y'
- 19: lemma tag_inj {y y'
- 22: def idx {S :
- 24: lemma expand_ext {S :
- 31: lemma expand_exists {S :
- 35: lemma expand_ports {S :
- 41: lemma expand_diagram {S :
- 56: lemma mem_bd {p d}
- 59: lemma no_leg {p} (h
- 63: lemma piece_nodup {p} (h
- 65: def shapes : Finset
- 69: lemma mem_shapes {s} :
- 73: lemma card_shapes : (A.shapes
- 79: abbrev box : Box
- 87: def fills (s :
- 94: lemma fills_finite (s :
- 98: lemma isPatch_fills (hm :

### GaussianModel/Foundations/PlanarCrossing/Cut/Tilings.lean

- 9: lemma exists_enum {D :
- 14: lemma graph_equiv [Fintype ι]
- 30: def lifts (D :
- 32: lemma card_lifts {D :
- 44: lemma isPatch_count [Fintype T]

### GaussianModel/Foundations/PlanarCrossing/Cut/UncountedShapes.lean

- 7: structure PlaneGluingFamily (b M
- 27: lemma card_le_join {α :
- 31: theorem exists_planeGluingFamily (names :

### GaussianModel/Foundations/PlanarCrossing/Defs.lean

- 7: def ofInt (K :
- 11: def Near (ε :
- 14: def nearSpan (K :
- 17: def Rounds (ε :
- 20: def crossing (N :
- 22: def IsSquare {N :
- 28: def IsThin (δ :
- 34: def CrossingBuilt : Prop
- 39: def Claim : Prop

### GaussianModel/Foundations/PlanarCrossing/Division/Defs.lean

- 7: def fld (w y
- 13: def mass (A :
- 16: def pull (A B
- 19: def Choice (x B
- 22: def Step (x :
- 28: structure Par where
- 36: def s : ℕ
- 38: def Q : ℕ
- 40: def d : ℕ
- 42: def hb : ℕ
- 44: def vert (y :
- 46: def nb (y j
- 48: def own (y t
- 50: def labelledPorts (y :
- 54: structure Passes (X :
- 66: structure OnSurface {L E
- 73: def PiecesClaim : Prop

### GaussianModel/Foundations/PlanarCrossing/Division/EdgeIncidenceWire.lean

- 9: lemma mem_ports {f :
- 12: lemma mate_mem {N :
- 15: lemma edge_mem {N :
- 19: lemma OnSurface.nodup_ports (h :
- 22: lemma OnSurface.owner (h :
- 30: lemma OnSurface.place (h :
- 37: lemma OnSurface.lt (h :
- 40: structure IsEdgeNumberingWire (ports :
- 46: lemma OnSurface.exists_isEdgeNumberingWire (h :
- 74: lemma IsEdgeNumberingWire.cases {n} (h

### GaussianModel/Foundations/PlanarCrossing/Division/Euler.lean

- 10: lemma turns_op (op :
- 16: lemma turns_zero (v :
- 21: lemma turns_sum {φ :
- 27: lemma exists_small_spanning_set_boundary {σ M
- 54: lemma another_port (h :
- 83: noncomputable def ends (ports
- 86: lemma ends_apply (h :
- 91: lemma ends_single (h :
- 103: theorem card_pairs_le {Γ :
- 217: theorem sparse {Γ :

### GaussianModel/Foundations/PlanarCrossing/Division/Main.lean

- 13: lemma allPorts_map : allPorts
- 16: lemma paired_map (h :
- 21: lemma linked_map (h :
- 26: lemma loose_map_le : (loose
- 30: lemma countP_ports (ports :
- 36: lemma countP_le_add {α :
- 47: theorem piecesClaim : PiecesClaim
- 122: lemma rename_labelledPorts {L E
- 128: lemma exists_subsets (Q :
- 135: theorem divisionClaim : DivisionClaim

### GaussianModel/Foundations/PlanarCrossing/Division/Pieces.lean

- 8: lemma fld_succ (w y
- 11: lemma fld_ext {w n
- 20: lemma exists_fld (w n
- 34: structure Labels (f :
- 39: lemma Labels.ext (h :
- 50: lemma exists_labels (hG :
- 62: lemma Labels.step_iff (h :
- 75: def pieces : Finset
- 77: lemma Labels.inj (h :
- 79: lemma Labels.mem (h :
- 83: lemma Labels.sum_pieces {M :
- 89: lemma Labels.val (h :
- 93: lemma Labels.bind_pieces (h :
- 99: lemma Labels.passes (h :
- 116: theorem Labels.only (h :

### GaussianModel/Foundations/PlanarCrossing/Division/Ranks.lean

- 7: lemma step_congr {g N
- 26: def Steps : Prop
- 28: lemma mass_eq (h :
- 34: lemma Steps.unique (h :
- 63: lemma Move.steps (h :
- 96: structure Solves (r :
- 101: structure IsTrue (γ :
- 110: theorem Solves.unique (h :
- 120: theorem exists_true {γ :

### GaussianModel/Foundations/PlanarCrossing/Division/Stage.lean

- 7: structure Cubic where
- 13: lemma sum_min_le (S :
- 34: lemma exists_kernel (S :
- 48: def link (A B
- 50: def colourClassMass (A :
- 52: def rk (A :
- 54: def cut : ℕ
- 56: structure Conn : Prop
- 61: def Sparse (γ :
- 64: structure Move (π :
- 72: lemma link_comm (A B
- 75: lemma link_pos {A B
- 78: lemma sum_link (F :
- 91: lemma colourClassMass_eq {A :
- 98: lemma colourClassMass_pos {A :
- 102: lemma card_le_colourClassMass (A :
- 105: lemma cut_comp (π :
- 111: lemma rk_mod {A :
- 113: lemma rk_inj {A B
- 116: lemma exists_move (hN :
- 130: lemma Move.conn (h :
- 145: lemma Move.colourClassMass_comp_le (h :
- 164: lemma Move.cut_le (h :

### GaussianModel/Foundations/PlanarCrossing/Drawing/Arrays.lean

- 11: def words (bd :
- 15: lemma mem_words : ys
- 20: lemma length_of_mem (h :
- 22: lemma below_of_mem (hb :
- 29: lemma mem_words_const (hb :
- 37: lemma card_words_le (hb :
- 48: lemma sum_words_nil : ∑
- 50: lemma sum_words_cons (d) :
- 53: lemma sum_words_append : ∑
- 56: lemma sum_words_reverse : ∑
- 62: def lab (l :
- 64: def up (X :
- 66: lemma labelMultiset_cons (d y)
- 68: lemma lab_append_eq_add (h :
- 74: lemma addIndex_mem_up (d :
- 77: lemma map_zip (h :
- 80: lemma mem_up_of_mem_labelMultiset (h :
- 86: lemma lab_notMem_up (h :
- 88: lemma lab_reverse_eq_map_mate (h :
- 93: lemma bal_lab_add_iff_eq (nd :
- 118: def arr (bd :
- 121: lemma arr_mem_off_up (h :
- 124: lemma eqv_peel {A :

### GaussianModel/Foundations/PlanarCrossing/Drawing/Basic.lean

- 11: def Bal (D :
- 13: lemma paired_iff {G :
- 18: lemma eq_or_eq_mate (h :
- 21: lemma Bal.mem (h :
- 26: lemma Bal.add_iff (h :
- 29: lemma Bal.filter (h :
- 34: lemma balanced_add_iff (p :
- 40: lemma balanced_both (I :
- 42: def ren (f :
- 46: lemma rename_injective₂ {f :
- 48: lemma map_rename_mate (f :
- 51: lemma Bal.map (h :
- 53: lemma balanced_map_iff {f :
- 58: lemma allPorts_map (f :
- 64: def flux (f :
- 71: lemma flux_congr_of_eq (h :
- 73: lemma turns_append : Turns
- 76: lemma turns_congr (h :
- 83: lemma turns_map {φ :
- 88: lemma turns_reverse (h :
- 95: lemma eq_add_flux_of_turns (h :
- 102: lemma turns_filter (p :
- 112: lemma exists_turns (f :
- 128: def Flat (G :
- 130: lemma mem_outerVertex {ls :
- 132: lemma isDisc_of_map (f :

### GaussianModel/Foundations/PlanarCrossing/Drawing/Contraction.lean

- 11: lemma mem_loose {G :
- 14: lemma allPorts_glue (u₁ u₂
- 20: lemma flat_glue {u₁ u₂
- 50: lemma flat_filter {v :
- 72: lemma exists_flat (q :
- 111: lemma exists_exit {p q
- 131: lemma isDisc_contract {E :
- 181: theorem contract : ContractClaim

### GaussianModel/Foundations/PlanarCrossing/Drawing/DrawnNetworksGadget.lean

- 12: structure PlaneDrawingGadget (bd :
- 23: lemma PlaneDrawingGadget.step {u A
- 60: lemma split_list {α :
- 64: def freshEdgesFrom (fresh :
- 66: theorem nonempty_planeDrawingGadget {fresh :

### GaussianModel/Foundations/PlanarCrossing/Drawing/Main.lean

- 10: abbrev fill (S :
- 20: lemma covers_fill : Covers
- 23: lemma covers_expand (m :
- 26: lemma sum_sigma_fst {ι A
- 30: lemma total_fill (hS :
- 42: lemma contraction_eq {E :
- 69: theorem draw : DrawClaim

### GaussianModel/Foundations/PlanarCrossing/Drawing/Sums.lean

- 11: lemma finite_card_le (T :
- 15: def fib [Finite T]
- 21: lemma sum_fib [Fintype T]
- 37: abbrev Arr (W :
- 39: def mon (D :
- 41: lemma mon_zero : mon
- 43: lemma mon_add (D D'
- 46: def close : Arr
- 48: lemma close_mon (D :
- 51: def Off (X :
- 55: lemma mon_mem {D :
- 57: lemma off_mul (ha :
- 65: lemma off_prod {G :
- 69: def Eqv (X :
- 71: lemma eqv_of_mon (h :
- 79: lemma Eqv.trans (h :
- 81: lemma Eqv.mono (h :
- 84: lemma Eqv.mul (h :
- 87: lemma eqv_prod {G :
- 98: lemma finite_of_good {S :
- 101: lemma nodup_of_good {S :
- 110: def Covers (P :
- 113: lemma map_ren_rim {E E'
- 117: lemma legWords_fst (b x)
- 122: lemma mem (h :
- 129: lemma good (h :
- 136: lemma tight (h :
- 139: lemma total (h :

### GaussianModel/Foundations/PlanarCrossing/Drawing/TagSubstitution.lean

- 12: abbrev Vertex := Σ
- 14: def vertexPorts (t :
- 16: def blow (G :
- 22: lemma count_blow (G) (t
- 34: lemma blow_injective : (blow
- 37: lemma map_blow_cons (τ G)
- 40: lemma mem_vertexPorts {t :
- 45: lemma balanced_blow (G D)
- 60: lemma vertexPorts_off {τ} {t
- 63: lemma count_inner {t :
- 87: lemma exists_blow [Fintype Tag]
- 97: lemma isDisc_blow {ls} {G
- 122: lemma close_blow {G :

### GaussianModel/Foundations/PlanarCrossing/Drawing/VertexSplitting.lean

- 11: lemma allPorts_peel (u A
- 17: lemma mem_both {B :
- 21: lemma nodup_both {B :
- 29: lemma flat_peel {u A
- 68: lemma isDisc_peel {ls :

### GaussianModel/Foundations/PlanarCrossing/Machines.lean

- 9: inductive Circuit {Ω :
- 15: def Fast (h n
- 20: structure Guess where
- 25: def Guess.wt (M :
- 27: structure Guess.Fits (M :
- 33: structure Machine extends Guess
- 36: def Machine.value (M :
- 41: structure Machine.Fits (M :
- 45: structure Post extends Guess
- 50: def Post.value (M :
- 57: structure Post.Fits (M :
- 65: structure Report where
- 72: def Report.ports (R :
- 74: def Report.count (R :
- 76: structure Report.Fits (R :
- 86: structure System where
- 92: structure System.Fits (S :
- 99: def System.systemCounterSum (S :
- 102: def System.runs (S :
- 106: def System.value (S :
- 108: def System.Small (S :
- 111: def MachineClaim : Prop
- 116: def SortClaim : Prop
- 120: def PackClaim : Prop
- 125: def globalPorts {E :
- 136: def CountedTileSet.Placed (P :
- 139: instance (P : CountedTileSet)
- 141: def CountedTileSet.Placed.ports {P :
- 143: def inputLegs (h :
- 146: def CountedTileSet.surfaces (P :
- 149: def CountedTileSet.frameTotalCount (P :
- 152: def SurfaceClaim : Prop
- 159: def UniversalClaim : Prop
- 164: def NarrowClaim : Prop

### GaussianModel/Foundations/PlanarCrossing/Main.lean

- 17: theorem claim : Claim

### GaussianModel/Foundations/PlanarCrossing/Packing/Bounds.lean

- 11: lemma raw_lt_two_pow (H :
- 26: lemma plus_lt (H :
- 30: lemma minus_lt (H :
- 34: lemma tally_eq (H :
- 41: lemma diff_eq (H :
- 48: lemma final_iff_tally (H :
- 58: lemma size_le (H :
- 65: lemma state_le (H :
- 88: lemma prod_state (H :

### GaussianModel/Foundations/PlanarCrossing/Packing/Line.lean

- 9: def opt {M :
- 13: def size : ℕ
- 15: def rank : ℕ
- 17: def Packed (N :
- 21: def items (N :
- 23: def offset (R :
- 25: def place (R :
- 29: lemma mem_items_iff : a
- 31: lemma Packed.key_lt (H :
- 36: lemma Packed.key_lt_iff (H :
- 44: lemma Packed.sum_items_eq_sum_range {M :
- 54: lemma Packed.offset_eq (H :
- 62: lemma Packed.valid (H :
- 66: lemma Packed.place_items_eq (H :
- 79: lemma offset_lt (ha :
- 83: lemma offset_lt_sum (ha :
- 86: lemma offset_lt_iff (ha :
- 93: lemma place_spec (h :
- 99: lemma place_offset (hR :
- 107: lemma items_place_eq (hR :
- 114: lemma packed_place (hR :
- 140: def fld (W a
- 142: def enc (W n
- 146: lemma fld_lt (W a
- 148: lemma fld_succ (j :
- 151: lemma encode_succ : enc
- 157: lemma encode_add (g g'
- 160: lemma encoding_lt_two_pow (h :
- 168: lemma fld_encode (h :
- 180: lemma encode_fld (ha :

### GaussianModel/Foundations/PlanarCrossing/Packing/Main.lean

- 14: lemma short_V (hP :
- 16: lemma short_W (hP :
- 18: lemma short_T (hP :
- 20: lemma easy_fld (hu :
- 22: lemma easy_key (hP :
- 25: lemma test_valid (hP :
- 28: lemma easy_opt {g :
- 31: lemma easy_size (hP :
- 34: lemma easy_rank (hP :
- 37: lemma easy_load (cn ci
- 42: lemma easy_gains (hP :
- 47: lemma easy_losses (hP :
- 52: lemma easy_next (hP :
- 57: lemma test_accepts (hP :
- 64: lemma easy_emit (R :
- 70: lemma easy_node {σ :
- 73: lemma easy_emit_item {σ :
- 76: lemma easy_sent (hP :
- 80: lemma easy_received (hP :
- 84: lemma routingSystem_fits (K :
- 109: theorem GaussianFoundations.Seed.packClaim : PackClaim

### GaussianModel/Foundations/PlanarCrossing/Packing/RoutingMachine.lean

- 12: def sent (u :
- 15: def got (u :
- 17: def Ok (u :
- 21: def routingSystem : Post
- 29: def Accepts (x :
- 34: def CounterWithinBound (x :
- 38: lemma slot_mod {σ i
- 65: lemma paired_iff_places (H :
- 84: lemma accepts_iff (hG :

### GaussianModel/Foundations/PlanarCrossing/Packing/State.lean

- 9: structure Setup (K :
- 26: def W : ℕ
- 28: def T : ℕ
- 30: def load (cn ci
- 33: def gains (u :
- 35: def losses (u :
- 37: def diff (a b
- 39: def Final (a b
- 41: def next (u :
- 48: def IsOrderedState (u :
- 55: def raw (cn ci
- 58: def up (i :
- 60: def down (i :
- 62: def state (i c
- 71: lemma input_mod (hi :
- 75: lemma input_lt (P :
- 77: lemma sup_range_add (g :
- 81: lemma enc_raw_add_load (cn ci)
- 90: lemma gains_eq (hg :
- 95: lemma prefix_eq (hg :
- 102: lemma state_zero (hc :
- 105: lemma next_eq (hi :
- 121: lemma cycle_iff (hG :
- 157: lemma place_lt {j :
- 159: lemma isOrderedState_iff (hG :
- 170: lemma final_iff (hG :

### GaussianModel/Foundations/PlanarCrossing/Packing/Value.lean

- 11: lemma place_le (hR :
- 16: lemma runs_finite (P :
- 20: lemma eq_of_place (hx :
- 27: lemma card_runs (hx :
- 35: def canon (P :
- 38: lemma canon_lt (hx :
- 45: lemma value_routingSystem (hx :
- 95: theorem agree_routingSystem (hx :

### GaussianModel/Foundations/PlanarCrossing/Packing/Words.lean

- 9: def emit (R :
- 11: def spread (R :
- 14: def slot (S :
- 18: def bag (n :
- 22: lemma count_bag (n z
- 25: lemma mem_bag {n z
- 27: lemma map_bag (n :
- 30: lemma card_bag (n :
- 32: def numPorts (R :
- 34: lemma count_emit (hM :
- 41: lemma count_spread (hd :
- 68: lemma bag_slot (i u
- 74: lemma odd_even_iff (A B
- 84: lemma ext_succ {A B
- 90: lemma chain_iff {J :
- 114: lemma delivered_iff (s s'
- 133: lemma paired_iff (G :
- 139: lemma count_allPorts (s :

### GaussianModel/Foundations/PlanarCrossing/PlanarityCertificate/Basic.lean

- 11: def Edged (d :
- 13: abbrev leg (l :
- 19: lemma mem_ports (hv :
- 21: lemma eq_or_mate (h :
- 24: lemma mem_outerVertex : d
- 26: lemma count_mate_of_paired (h :
- 30: lemma count_mate (h :
- 36: lemma count_leg (h :
- 46: lemma vertex_unique (h :
- 55: structure Simple (b :
- 61: lemma Simple.of_paired (hb :
- 69: def vx (G :
- 71: def nx (G :
- 73: lemma vx_mem_and_mem_vx (h :
- 75: def corners {α :
- 77: lemma mem_of_corner {α :
- 80: lemma turns_iff_list {φ :
- 91: lemma root_mem : leg
- 93: lemma eq_leg (hd :
- 98: lemma edged_of_mate (hd :
- 103: lemma vertexOf_eq₂ (hv :
- 107: lemma vertex_nodup (hv :
- 109: lemma rotate_eq (hv :
- 114: lemma map_nx : (allPorts
- 118: lemma sum_nx (hv :
- 123: lemma forall_corners (hv :
- 127: lemma turns_iff (hv :
- 134: lemma around {p :

### GaussianModel/Foundations/PlanarCrossing/PlanarityCertificate/Main.lean

- 10: abbrev Label := Bool
- 12: def markOf (m :
- 14: def Valid (b B
- 17: lemma exists_valid {b B
- 55: theorem labelledPlaneGraphStatement_holds : LabelledPlaneGraphStatement

### GaussianModel/Foundations/PlanarCrossing/PlanarityCertificate/Nested.lean

- 11: def opened (G :
- 14: def passed (b :
- 16: def rise (μ :
- 19: lemma mem_opened : d
- 22: lemma mem_passed : l
- 27: structure Nested (b :
- 33: def colour (b :
- 36: lemma planarityCertificate_lemma2 (n :
- 39: lemma planarityCertificate_lemma3 (f :
- 50: lemma mem_opened_succ (hd :
- 58: lemma opened_after (hd :
- 67: lemma sum_opened_after {A :
- 92: lemma passed_after {α :
- 99: lemma mem_passed_succ (hd :
- 106: lemma passed_edged (hd :
- 109: lemma passed_leg (hl :
- 115: lemma colour_after {g :
- 125: lemma planarityCertificate_lemma1 {g :
- 130: theorem plane_of_nested (N :
- 187: lemma colour_of_plane (hp :
- 245: theorem nested_of_plane (hp :

### GaussianModel/Foundations/PlanarCrossing/PlanarityCertificate/SimpleGraphs.lean

- 11: structure Step (b :
- 16: def Mark.Small (b B
- 18: structure Passes (b B
- 31: lemma step {d} (hd
- 35: lemma at_leg {l} (hl
- 39: lemma tour : Tour
- 41: theorem nested : Nested
- 82: lemma Tree.depth_le (T :
- 92: lemma find_congr {α :
- 95: theorem Simple.unique (S :
- 122: def Joined (G :
- 126: lemma Simple.exists_tree (S :
- 160: lemma Tree.exists_tour (T :
- 178: lemma lt_card_of_descent {α :
- 190: theorem exists_certificate (hb :

### GaussianModel/Foundations/PlanarCrossing/PlanarityCertificate/Soundness.lean

- 11: def relabel (f :
- 21: lemma passes_relabel (f :
- 78: def Locally (b B
- 81: lemma Locally.legs (h :
- 84: lemma no_false_leg (h :
- 88: def allCorners (G :
- 90: lemma allCorners_fst : (allCorners
- 93: lemma allCorners_snd : (allCorners
- 97: theorem tight (h :
- 149: lemma glue (h :
- 169: theorem times_nodup (h :
- 197: theorem sound (hb :

### GaussianModel/Foundations/PlanarCrossing/PlanarityCertificate/SpanningTreeTour.lean

- 19: structure TreeAt (μ :
- 26: def Branch (μ :
- 28: def Chord (μ :
- 30: def cross (μ :
- 32: def after (G :
- 37: lemma after_cross : after
- 39: lemma map_cross (h :
- 52: lemma map_after (μ) :
- 58: lemma cross_mem (hd :
- 62: lemma after_mem (hd :
- 65: lemma after_surj (μ) (hd
- 68: lemma after_inj (hd :
- 73: structure Tree (b :
- 81: lemma of_up (hd :
- 85: lemma descend {p :
- 98: lemma linked : Linked
- 104: lemma acyclic (g :
- 127: lemma reach : ∀
- 156: structure Tour (b :
- 165: lemma walk {p :
- 175: lemma time_inj (hd :
- 180: lemma time_last (hd :
- 185: lemma time_mate (hd :

### GaussianModel/Foundations/PlanarCrossing/PlaneGraphs.lean

- 11: abbrev Port (W :
- 13: def mate (d :
- 19: lemma mate_injective : Function.Injective
- 20: lemma mate_ne (d :
- 22: abbrev Net (W :
- 24: def allPorts (G :
- 30: lemma mem_allPorts {d} {G
- 32: def Paired (G :
- 34: def loose (G :
- 36: structure Linked (G :
- 41: structure IsCycle (G :
- 45: def Turns (φ :
- 49: def IsBoundary (G :
- 52: def Handles (γ :
- 55: def outerVertex (ls :
- 57: structure IsDisc (ls :
- 64: structure Box (L :
- 73: def Box.diagrams (S :
- 75: def Box.Good (S :
- 78: def Box.Tight (S :
- 81: def Box.total [CommSemiring A]
- 84: def addIndex (d :
- 86: def Box.expand (S :
- 98: def legWords (b :
- 100: def Box.contraction [CommSemiring A]
- 103: abbrev Counter := ℕ
- 105: def weight (c :
- 107: abbrev Series := AddMonoidAlgebra
- 109: def mono (c :
- 111: structure CountedTileSet extends Box
- 115: structure CountedTileSet.Fits (P :
- 125: def CountedTileSet.diagramCounter (P :
- 127: def neighbour {h :
- 129: def input (h :
- 131: def numLegs (h w
- 133: abbrev Setting (h w
- 135: def nodeBits {h w
- 144: def CountedTileSet.fillings (P :
- 147: def CountedTileSet.value (P :
- 149: def CountedTileSet.Size (P :
- 152: def Agree (ε a

### GaussianModel/Foundations/PlanarCrossing/PlaneNetworks.lean

- 9: lemma Below.mono (h :
- 11: lemma Below.one (hu :
- 14: lemma Below.two (hu :
- 18: lemma Plane.congr (h :
- 24: lemma Plane.mono (h :
- 30: lemma Plane.le_pow (h :
- 57: lemma Plane.widen (h :
- 81: lemma Plane.exists_widen (h :
- 85: lemma Plane.exists_merge (h :
- 97: lemma Plane.exists_split (h :
- 109: def Drawn (m m'
- 111: lemma Drawn.imp (h :
- 115: lemma plane_one (hm :
- 121: lemma Below.exists_concat (h :
- 126: lemma Drawn.sum_last (h :
- 138: lemma Drawn.sum_lasts {q :
- 148: lemma Drawn.row (h :
- 205: theorem gridClaim : GridClaim

### GaussianModel/Foundations/PlanarCrossing/RibbonCutting/Codes.lean

- 13: lemma fld_lt (W a
- 15: lemma fld_zero (W a
- 17: lemma fld_succ (W a
- 20: lemma fld_ext (ha :
- 28: lemma exists_fld (Q :
- 39: def IsCode (W Q
- 44: def members (W a
- 46: def decode (W Q
- 48: lemma IsCode.sorted (h :
- 55: lemma IsCode.val (h :
- 58: lemma IsCode.inj (ha :
- 69: lemma exists_code (hQ :
- 91: lemma mem_decode {x :
- 95: lemma sum_decode (f :
- 103: lemma forall_decode (P :
- 107: lemma exists_decode (P :

### GaussianModel/Foundations/PlanarCrossing/RibbonCutting/Glue.lean

- 13: def Bal (D :
- 15: lemma paired_iff {G :
- 17: lemma Bal.add_iff {A B
- 20: def recode (f :
- 22: lemma Bal.map {D :
- 27: lemma recode_recode {D :
- 32: lemma allPorts_recode {α :
- 36: lemma loose_recode {G :
- 41: lemma mem_loose {G :
- 43: lemma loose_le (G :
- 45: lemma exists_inner {G :
- 53: structure Setup (L E
- 69: def net (Y :
- 71: def outside (ls :
- 73: structure Sound (X :
- 79: def graphs (ls :
- 81: def Tame (ls :
- 85: lemma erase (Y :
- 93: lemma bal_iff (h :
- 105: lemma paired_erase (h :
- 111: lemma nodup_net (h :
- 122: lemma card_loose (Y :
- 125: lemma card_loose_le (Y :
- 135: lemma Tame.onSurface (h :
- 149: structure RibbonCuttingDef1 (Z :
- 160: def complete (ls :
- 163: def labelled (R :
- 165: def graph (R :
- 169: lemma sound {a} (h
- 171: lemma ok_labelled (h :
- 176: lemma inner (h :
- 190: lemma mem_complete : R
- 196: lemma graph_mem (h :
- 199: lemma passes (h :
- 202: theorem bijOn (hP :
- 228: lemma report_ne (hZ :
- 239: lemma eq_of_report (hZ :
- 250: lemma sum_report (hP :

### GaussianModel/Foundations/PlanarCrossing/RibbonCutting/Main.lean

- 11: def Framed.elt (F :
- 19: lemma easy_elt_comp (hb :
- 22: lemma forall_part {R :
- 27: lemma exists_part {R :
- 31: lemma sum_part {f :
- 39: lemma test_shows (hb :
- 42: lemma test_nodup : Test
- 45: lemma easy_mass (hb :
- 49: lemma easy_pull (hb :
- 53: lemma test_choice (hb :
- 58: lemma test_step : Test
- 64: lemma test_sound : Test
- 70: lemma test_valid : Test
- 75: lemma easy_plus (hb :
- 79: lemma easy_minus (hb :
- 83: lemma easy_start (s :
- 94: lemma fits_seq {D :
- 138: theorem fits (D :
- 145: theorem narrow (hS :

### GaussianModel/Foundations/PlanarCrossing/RibbonCutting/PolynomialCircuit.lean

- 16: def len (y :
- 18: def Shows (c :
- 20: lemma mem_net (c :
- 23: lemma loose_iff (D :
- 31: lemma nodup_iff : (allPorts
- 40: lemma ports_ne_inr_iff_kind_lt (y j
- 52: lemma sound_iff : F.setup.Sound
- 65: lemma step_iff {g N
- 88: structure Poly (D :
- 95: structure Pick {D :
- 102: def F : Framed
- 103: lemma large : p.F.Large
- 104: lemma two_le : 2
- 105: lemma w_le : p.F.w
- 106: lemma Q_le : p.F.par.Q
- 112: lemma easy_fld (hc :
- 114: lemma easy_pair (ha :
- 116: lemma easy_quad (ha :
- 119: lemma test_code (hc :
- 125: lemma short_h : Short
- 126: lemma short_w : Short
- 127: lemma short_Q : Short
- 128: lemma short_k : Short
- 130: lemma short_a : Short
- 131: lemma short_s : Short
- 132: lemma short_d : Short
- 133: lemma short_heightParameter : Short
- 135: lemma easy_vert (ha :
- 137: lemma easy_neighbour (ha :
- 140: lemma easy_par_own (ha :
- 142: lemma easy_idx (ha :
- 144: lemma easy_size : Easy
- 146: lemma easy_table (T :
- 156: lemma easy_place (ha :
- 160: lemma easy_kind (ha :
- 164: lemma short_len (ha :
- 171: lemma easy_side (ha :
- 174: lemma easy_word (ha :
- 178: lemma easy_port (ha :
- 182: lemma easy_half (ha :

### GaussianModel/Foundations/PlanarCrossing/RibbonCutting/System.lean

- 14: def half (a i
- 16: def part (a i
- 18: def Valid (a :
- 22: def item : Report
- 29: def node : Report
- 36: def system : System
- 38: structure Large : Prop
- 44: lemma Large.Q_le (H :
- 47: lemma Large.hb_le (H :
- 52: lemma Large.sq_le (H :
- 57: lemma Large.port_lt (H :
- 76: lemma toPort_inj : Function.Injective
- 78: def Large.items (H :
- 118: lemma deg_eq (R :
- 120: lemma Large.deg_le (H :
- 125: lemma count_le (i j)
- 127: lemma count_ne {i j}
- 132: lemma toNat_le {z :
- 135: lemma Large.sum_lt (H :
- 144: lemma Large.tally_eq (H :
- 157: lemma outside_eq (x) :
- 167: lemma Large.mem_runs (H :
- 176: theorem Large.value_eq (H :
- 182: theorem Large.small (H :

### GaussianModel/Foundations/PlanarCrossing/RibbonCutting/Words.lean

- 12: def quad (a b
- 17: lemma pair_lt {a b
- 20: def sideOf (h w
- 22: def wordOf (h w
- 28: def toPort (c :
- 30: def ofPort (d :
- 38: def codeOf (h w
- 41: structure Framed where
- 52: abbrev Tile := {t
- 54: def size : ℕ
- 56: lemma size_le : F.size
- 58: lemma size_le' : F.size
- 60: def tile : Fin
- 62: def raw (i :
- 64: def count (i :
- 66: lemma length_raw_le_three (i) :
- 68: lemma lt_numLegs_of_mem_raw {i k
- 73: def words : List
- 75: lemma mem_words {i d}
- 79: def edge (e :
- 81: lemma edge_le (e) :
- 87: def place (i j
- 89: def kind (i j
- 91: lemma place_le (i j)
- 98: abbrev Edge := (ℕ
- 100: def ports (v :
- 102: def par : Par
- 104: def code : (ℕ
- 109: def used : Set
- 111: lemma code_inj : Set.InjOn
- 120: def setup : Setup
- 139: def idx (y :
- 141: def port (y j
- 144: lemma mod_min (i r
- 149: lemma net_eq (Y :
- 168: def name (t :
- 170: lemma name_div (t) :
- 173: lemma name_mod (t) :
- 175: lemma name_inj : Function.Injective
- 179: lemma name_div_two_pow_lt_size (t) :
- 181: lemma ports_name : F.setup.ports
- 184: lemma count_name (t) :
- 186: lemma name_bij (x) :
- 200: def graphCounter (G :
- 202: lemma graphCounter_name (R) :
- 208: lemma value_eq : F.P.value
- 212: lemma tame : F.setup.Tame
- 227: lemma card_le {V G}

### GaussianModel/Foundations/PlanarCrossing/SortingNetworks/BatcherBitonic.lean

- 7: def pick (d :
- 9: def layer (j k
- 14: lemma testBit_up : (p
- 16: lemma exists_down (h :
- 20: lemma up_lt (hj :
- 27: lemma layer_low (h :
- 30: lemma layer_high (h :
- 33: lemma layer_lt {m :
- 36: def Step (H j
- 40: lemma step_iff (hj :
- 54: def bag (N :
- 56: lemma bag_eq_pairs (hj :
- 69: lemma bag_layer (hj :
- 77: def Bitonic (n :
- 80: lemma Bitonic.halve {n :
- 100: def Rising (n :
- 102: lemma Rising.exists {n :
- 108: def Beyond (c :
- 110: def run (l :
- 112: def merger (k :
- 116: lemma testBit_block {i u
- 119: lemma run_merger (c :
- 166: def sorter : ℕ
- 170: lemma run_sorter (c k
- 191: lemma sorter_mono {q :
- 194: lemma mem_merger {q :
- 197: lemma mem_sorter {q :
- 202: lemma length_merger : (merger
- 204: lemma length_sorter : (sorter
- 209: lemma bag_run {l :
- 214: lemma bag_eq_list (N :
- 219: theorem bag_eq_iff : bag

### GaussianModel/Foundations/PlanarCrossing/SortingNetworks/Main.lean

- 8: structure Par (K :
- 15: noncomputable def Par.machine {K
- 19: lemma easy_digit (ha :
- 21: lemma easy_pick {d :
- 24: lemma axis_sense_le (H m
- 29: lemma short_axis (ha :
- 32: lemma short_sense (ha :
- 35: lemma short_depth (ha :
- 38: lemma short_β (hP :
- 41: lemma easy_machine_ok (hP :
- 57: lemma Par.eventually_fits (K :
- 78: theorem sortClaim : SortClaim

### GaussianModel/Foundations/PlanarCrossing/SortingNetworks/RoutingMachine.lean

- 10: def dig (s x
- 12: lemma testBit_digit (s x
- 15: lemma digit_mod_two_pow {s x
- 20: lemma mod_eq_of_digit_eq {s x
- 27: lemma sum_lt {s n
- 32: lemma digit_sum_mul_two_pow {s n
- 40: def axis (H m
- 42: def sense (H m
- 44: lemma axis_sense {H :
- 50: def rows (H :
- 55: lemma rows_lt {H b
- 60: lemma rows_eq {H D
- 72: structure Passes (H R
- 76: lemma passes_iff {H R
- 97: def Check (u a
- 110: def deliver : Machine
- 116: def home (p :
- 118: def spread (φ :
- 122: lemma spread_place (φ :
- 127: lemma forall_lt_mul {J V
- 132: lemma forall_place {P :
- 135: lemma bag_spread (φ :
- 144: lemma view_eq (a :
- 160: lemma input_mod (x :
- 164: lemma valid_iff_sorting (hh :
- 185: theorem value_deliver (hh :

### GaussianModel/Foundations/PlanarCrossing/Surface/FillingIncidence.lean

- 11: lemma paired_iff [DecidableEq W]
- 17: lemma paired_of_mem [DecidableEq W]
- 30: lemma count_inr_allPorts_rim_cons (e s)
- 34: lemma count_true_allPorts_rim_cons (e) :
- 39: lemma count_false_allPorts_rim_cons (hG :
- 45: lemma paired_rim_cons_counts (hG :
- 54: lemma box_legs (S :
- 57: lemma mem_legWords {b z
- 59: lemma count_legWords (b z
- 65: lemma mem_inputLegs {h x
- 69: lemma nodup_inputLegs (h x)
- 76: def gp (h w
- 79: lemma globalPorts_eq (h w
- 81: def pos (h w
- 85: lemma pos_not_lt : ¬
- 87: lemma pos_div (hp :
- 90: lemma pos_mod (hp :
- 93: lemma pos_inj {r' p'}
- 96: lemma pos_lt (hr :
- 99: lemma lt_numLegs (hk :
- 101: lemma place_cases (hk :
- 117: lemma gp_input_leg (hk :
- 120: lemma gp_same_node (hp :
- 124: lemma gp_other_node (hp :
- 131: lemma nodeBits_input (hk :
- 134: lemma nodeBits_pos_eq_setting (hr :
- 139: lemma nodeBits_other (hr :
- 146: lemma neighbour_bijective (r :
- 150: inductive Ok (h w
- 156: lemma gp_inj {i j
- 167: lemma ok_of_mem_ports (t :
- 175: def part (R :
- 180: lemma part_cons (t :
- 183: lemma sum_part {M :
- 190: lemma sum_card_part (R :
- 193: abbrev near (R :
- 195: abbrev whole (R :
- 197: lemma mem_near {R :
- 200: lemma mem_whole {R :
- 207: lemma count_gp (R :
- 221: lemma whole_legs (R :

### GaussianModel/Foundations/PlanarCrossing/Surface/Fillings.lean

- 11: lemma mem_diagrams {D :
- 17: lemma leg_mem {D :
- 23: lemma toNat_inj {a b
- 25: lemma exists_bits (hT :
- 64: lemma count_inputLegs (i :
- 70: lemma exists_setting (hh :
- 95: lemma mem_surfaces {y} (hy
- 127: lemma count_part (R :
- 132: lemma part_injective : Function.Injective
- 135: lemma exists_part {y D}
- 147: lemma setting_unique {y y'
- 153: lemma sum_tally (R :
- 157: theorem value_eq (hh :

### GaussianModel/Foundations/PlanarCrossing/Surface/Main.lean

- 11: lemma turns_map {φ :
- 20: lemma sum_paired {G :
- 26: lemma exists_colours {b :
- 72: theorem handles (hP :
- 135: theorem surfaceClaim : SurfaceClaim

### GaussianModel/Foundations/PlanarCrossing/Trees/CrossingHypothesis.lean

- 10: def cycle (u v
- 13: def thin (k :
- 15: lemma few_wired_cycle_of_isSquare {N ab
- 79: lemma few_thin_of_isThin {δ :
- 93: def CrossingIsThinCycleCombination (k q
- 97: theorem uncross (H :

### GaussianModel/Foundations/PlanarCrossing/Trees/Main.lean

- 10: def terms (n ℓ
- 14: lemma neg_mem_terms {n ℓ
- 18: def onLegs (p n
- 21: lemma Expanded.isSumOfAtMost_terms_smul {p m₀
- 46: lemma eventually_poly_le (c e
- 53: lemma few_terms_onLegs (Q c
- 76: lemma few_terms_smul_sub (H :
- 107: lemma exists_digits_few {M :
- 126: lemma IsSumOfAtMost.exists_fin {M :
- 131: theorem _root_.GaussianFoundations.Seed.treesClaim : TreesClaim

### GaussianModel/Foundations/PlanarCrossing/Trees/Moves.lean

- 11: lemma sum_crossing {N :
- 17: lemma IsNetworkOnWiring.substitute (e :
- 76: lemma isNetworkOnWiring_single {N :
- 81: def Deg (W :
- 83: def Flat (W :
- 85: def len : Sym2
- 88: lemma len_le (e :
- 94: lemma len_lt {a b
- 106: def pieces (p :
- 109: theorem all_moves {q s

### GaussianModel/Foundations/PlanarCrossing/Trees/NetworksOnWirings.lean

- 13: def IsSumOfAtMost (S :
- 15: lemma IsSumOfAtMost.zero : IsSumOfAtMost
- 17: lemma IsSumOfAtMost.of_mem (h :
- 19: lemma IsSumOfAtMost.le (h :
- 21: lemma IsSumOfAtMost.subset (h :
- 23: lemma IsSumOfAtMost.add (h :
- 28: lemma IsSumOfAtMost.sum {u :
- 36: lemma IsSumOfAtMost.of_sum [Fintype ι]
- 39: lemma IsSumOfAtMost.bind (h :
- 50: lemma IsSumOfAtMost.trans (h :
- 52: lemma IsSumOfAtMost.map (h :
- 55: lemma IsSumOfAtMost.abs_le {S :
- 62: lemma IsSumOfAtMost.strip {G :
- 74: def wiringEdgeMultiset (ends :
- 82: lemma card_wires_eq_card (e :
- 84: lemma exists_wiringEdgeMultiset_eq (W :
- 87: def Tabled [DecidableEq I]
- 91: def IsNetworkOnWiring (b :
- 94: lemma Tabled.wired [DecidableEq I]
- 97: lemma IsNetworkOnWiring.tabled [DecidableEq I]
- 108: lemma IsNetworkOnWiring.le (h :
- 112: lemma tabled_card [DecidableEq I]
- 126: lemma IsNetworkOnWiring.abs_le (h :
- 132: lemma IsNetworkOnWiring.remove (h :

### GaussianModel/Foundations/PlanarCrossing/Trees/PatchesWiringsGrids.lean

- 12: lemma deg_wires_iff_card_le {I :
- 15: lemma Deg.card_le (h :
- 23: lemma isNetworkOnWiring_of_isPatch {n Q
- 79: def IsConstraintNetwork (m b
- 84: lemma IsNetworkOnWiring.isConstraintNetwork_of_network {T :
- 114: def Expanded (m₀ m
- 118: lemma IsConstraintNetwork.grid (grid :

### GaussianModel/Foundations/PlanarCrossing/Trees/PlanarNetworks.lean

- 11: def marg (s :
- 14: lemma marginal_eq_mul {s :
- 18: lemma marginal_union₂ {s t
- 28: lemma marginal_insert {s :
- 35: lemma Bough.leaf (enc :
- 43: lemma Bough.cap {b' :
- 55: lemma Flat.apex {W :
- 66: def arc (f :
- 69: lemma arc_congr (f :
- 76: lemma Flat.bough {W :
- 127: theorem IsConstraintNetwork.tree {W :

### GaussianModel/Foundations/PlanarCrossing/Trees/PlaneTreesDigits.lean

- 11: inductive Tree (B :
- 17: lemma sum_digits {B a
- 25: lemma Tree.digits {ℓ m
- 59: def Branch (B ℓ
- 63: lemma Branch.leaf : Branch
- 66: lemma Branch.node {ℓ ℓ'
- 86: def Bough (B b
- 90: lemma Bough.node {b b'

### GaussianModel/Foundations/PlanarCrossing/UniversalSystem/Description.lean

- 14: lemma exists_digits {q :
- 23: lemma exists_fields (hh :
- 37: def enc (h :
- 42: def Dom (h :
- 47: lemma enc_injOn_dom {name :
- 53: lemma encoding_lt_two_pow (hh :
- 63: lemma shift_enc_gp (name :
- 73: def used (P :
- 77: lemma exists_name {b r}
- 89: lemma dom_gp (hb :
- 97: lemma exists_table {T :
- 137: lemma exists_uses (hh :
- 163: lemma sum_flux_nodePorts_input (name :
- 171: theorem exists_input {V} (hh

### GaussianModel/Foundations/PlanarCrossing/UniversalSystem/LookupChain.lean

- 11: def flux (f :
- 19: lemma flux_map_eq_flux_comp (f :
- 22: lemma paired_iff_sum_flux_eq_zero {G :
- 39: def prev (X :
- 43: lemma prev_le (X u
- 45: lemma telescope {X :
- 58: lemma chain_unique {R :

### GaussianModel/Foundations/PlanarCrossing/UniversalSystem/Main.lean

- 10: structure Par where
- 16: lemma field_lt (u c
- 18: lemma cons_lt {a b
- 21: lemma word_lt (hh :
- 26: lemma link_lt (hh :
- 29: theorem system_fits : ∀ᶠ
- 73: theorem universalClaim : UniversalClaim

### GaussianModel/Foundations/PlanarCrossing/UniversalSystem/Runs.lean

- 9: structure Uses (h :
- 18: def ends : Finset
- 20: def run : Finset
- 22: def Fit : Prop
- 25: lemma spec (t) :
- 28: lemma ends_spec {p} (hp
- 34: lemma ends_le {p} (hp
- 36: lemma image_run : (U.run
- 41: lemma sum_run (F :
- 49: lemma sum_run' (F :
- 56: lemma run_injective : Function.Injective
- 65: lemma run_valid : ∀
- 71: lemma tally_run : (system
- 77: lemma card_run : #(U.run
- 81: lemma run_mem : U.run
- 90: lemma exists_run {R} (hR
- 112: theorem value_eq : (system

### GaussianModel/Foundations/PlanarCrossing/UniversalSystem/System.lean

- 11: def field (u c
- 13: def nodeOf (a :
- 14: def prevOf (a :
- 15: def rowOf (a :
- 16: def item (u p
- 18: def link (u n
- 20: def shift (i c
- 22: def tileDeg (u i
- 24: def inputWord (u k
- 26: def system : System
- 44: def tilePorts (u i
- 47: def nodePorts (u :
- 49: def counters (u c
- 51: def table (x :
- 53: lemma system_item_ports (a) :
- 58: lemma node_ports (u) :
- 62: lemma system_item_count (a) :
- 65: lemma item_rowOf_prevOf_nodeOf (a) :
- 70: lemma valid_iff {a} :
- 73: lemma room (hh :
- 79: lemma cons_mod {a q
- 81: lemma cons_div {a q
- 84: lemma rowOf_prevOf_nodeOf_item (hh :
- 90: lemma input_mod {i} (hi
- 93: lemma sum_table {M :
- 96: lemma paired_split (hh :

### GaussianModel/Foundations/Ultralimits/Basic.lean

- 8: def Lax.Surjective (φ :
- 10: theorem Lax.Surjective.comp {ψ :
- 13: theorem Hom.exists_lax (φ :
- 23: theorem Hom.exists_hom (φ :
- 31: theorem Lin.exists_image {M :
- 46: abbrev Ranked.of (r :
- 54: theorem Ranked.rk_of (r :
- 63: def Mat.linearMap {ι κ
- 68: abbrev Lin.ofModule : Lin
- 78: def Lin.Sub.ofModule {ι :
- 85: theorem Lin.Sub.map_ofModule (f :
- 86: theorem Lin.Sub.comap_ofModule (f :
- 93: def lin : Lin
- 101: def incl : Hom
- 103: def toLin (X :
- 111: theorem range_incl : Set.range
- 116: instance : Ranked P.lin
- 122: def emb : Emb
- 130: theorem complete_lin [Complete L]

### GaussianModel/Foundations/Ultralimits/Completeness.lean

- 11: theorem Ultra.exists (𝒰 :
- 22: def Ultraproduct (𝒰 :
- 24: instance : Ranked (Ultraproduct
- 26: def ultra (𝒰 :
- 29: def Families.Closed (P :
- 33: theorem Families.closed_top : (⊤
- 35: theorem Families.Closed.inf (h :
- 38: theorem Families.closed_of_approx
- 46: theorem complete [Unbounded (𝒰
- 57: def image (Q :
- 64: theorem exists_restrict (h :
- 78: protected theorem «exists» (𝒰
- 81: def limSpec {J :
- 90: theorem exists_spec (Λ' :
- 108: theorem exists_emb (Λ' :
- 118: theorem Ultra.complete [Unbounded (𝒰
- 120: instance [Unbounded (𝒰 :
- 122: def Ultra.iterate {J :

### GaussianModel/Foundations/Ultralimits/Defs.lean

- 8: structure UltraOn (𝒰 :
- 16: abbrev Ultra (𝒰 :
- 61: theorem tendsto_excess₂ (h :
- 64: theorem tendsto_dist (h :
- 67: theorem lim_le_iff (h :
- 70: theorem lim_eq_iff (h :
- 73: theorem lim_mono (h :
- 76: theorem lim_congr (h :
- 79: def limHom {J :
- 82: def limEmb {J :
- 93: theorem surjective (Y :
- 94: theorem tendsto_rk : Tendsto
- 95: theorem tendsto_excess₂ : Tendsto
- 96: theorem tendsto_dist : Tendsto
- 100: theorem lim_le_iff : Λ.lim
- 101: theorem lim_eq_iff : Λ.lim
- 102: theorem lim_mono (l :
- 103: theorem lim_congr (l :
- 105: def diag {L :
- 107: theorem diag_apply {L :

### GaussianModel/Foundations/Ultralimits/Diagonal.lean

- 7: class Unbounded (l :
- 10: theorem Unbounded.of_le_cofinite [Countable I]
- 13: theorem Unbounded.of_le_atTop {l :
- 15: theorem Unbounded.of_tendsto {J :
- 18: instance : Unbounded (atTop
- 19: instance : Unbounded (atTop
- 20: instance [Countable I] :
- 21: instance [Countable I] [Infinite
- 22: instance [l.NeBot] [Unbounded l]
- 26: theorem exists_slow {p :
- 34: theorem exists_diagonal {C :
- 42: theorem exists_diagonal_nat {A :
- 46: theorem exists_diagonal_pos {A :
- 54: theorem exists_slow_pos {p :

### GaussianModel/Foundations/Ultralimits/Henkin.lean

- 8: structure Null (L :
- 16: theorem Null.inf (N :
- 19: theorem Null.sup (N :
- 22: theorem Mat.exists_finite {V :
- 34: structure Node (L :
- 42: abbrev Var (L :
- 43: abbrev Term (L :
- 45: def var (p :
- 47: def val (ω :
- 52: theorem val_app (ω :
- 58: def Node.args (v :
- 59: def Node.own (v :
- 64: def Sat (S :
- 66: theorem Sat.mono {S T
- 68: theorem exists_type (S :
- 85: def Holds (S :
- 87: def Closed (S :
- 90: def Proves (t :
- 94: theorem Holds.mono (h :
- 96: theorem Closed.union (h :
- 99: theorem Holds.of_insert {v r
- 117: theorem Closed.conservative (h :
- 132: theorem Proves.of_mem (h :
- 134: theorem Proves.mono (h :
- 136: theorem Proves.inf : Proves
- 139: theorem proves_comap {f :
- 144: def proved (X :
- 151: theorem proves_bot : Proves
- 157: theorem Proves.witness {f :
- 179: theorem exists_generic (X :
- 199: theorem Null.exists_quotient (N :
- 234: def Quot : Lin
- 235: def proj : Hom
- 237: theorem proj_surjective : N.proj.Surjective
- 238: theorem proj_le_iff : N.proj
- 239: theorem proj_eq_iff : N.proj

### GaussianModel/Foundations/Ultralimits/Product.lean

- 8: private theorem app_eval {ι
- 11: private theorem map_aux (f
- 18: def Lin.product : Lin
- 28: def family {ι :
- 36: theorem mem_family {X :
- 38: theorem family_surjective (X :
- 50: theorem inf_family (X Y
- 51: theorem map_family (f :
- 52: theorem comap_family (f :
- 55: private theorem choose_family (X
- 58: def term (i :
- 70: def Hom.toProduct {K :
- 75: structure Families (L :
- 82: instance : CoeFun (Families
- 87: instance : Top (Families
- 88: instance : Min (Families
- 94: def toClass : Class
- 103: theorem bot : P
- 105: theorem prod {Y :
- 106: theorem sup (h :
- 107: theorem finsetInf {β :
- 109: theorem finsetSup {β :
- 111: theorem inter {X :
- 112: theorem reindex {e :
- 113: theorem pi {X :
- 114: theorem sigma {ι :
- 116: theorem left (h :
- 117: theorem right (h :
- 118: theorem pow {Q :
- 119: theorem tens {Y :

### GaussianModel/Foundations/Ultralimits/Quotient.lean

- 8: structure Prerank (L :
- 17: theorem rank_bot : r.rank
- 19: theorem rank_map {f :
- 23: theorem rank_comap (f :
- 27: theorem rank_prod (X :
- 35: theorem rank_sup_add_inf (X Y
- 43: theorem inf_null (h :
- 48: def null : Null
- 58: def Quot : Lin
- 59: def proj : Hom
- 61: theorem proj_surjective : r.proj.Surjective
- 62: theorem proj_le_iff : r.proj
- 64: private theorem rank_choose (X
- 68: instance : Ranked r.Quot
- 81: theorem excess_proj₂ (X Y
- 84: theorem dist_proj (X Y
- 87: theorem exists_quotient :

