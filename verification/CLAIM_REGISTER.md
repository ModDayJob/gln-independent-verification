# Claim register — 2026-12-30

| ID | Declaration or investigation | Evidence | Status |
|---|---|---|---|
| W-001 | GaussianModel/Foundations/Assembly/RiemannHypothesis.lean; Join.weilBound | Source import mapping: 586 local modules | Mapped; semantic equivalence and local kernel replay open |
| H-001 | Graph height and crossing inequalities | Geometry import graph, exact finite tests and diagnostic Lean source | Partial mathematical reconstruction; no decisive contradiction established |
| C-001 | TestsBoundedBy.exists_tensorDegreeStructure_hasSum_le | Charged-bit graph: 39 local modules; 5,754 lines excluding trailing blanks | Conditional conclusion reconstructed; dependencies not independently proved |
| C-002 | ChargedBits/Main construction | 69 local modules; 9,775 lines excluding trailing blanks | Partial reconstruction |
| C-003 | IndexedApproximation.local_val | Quadratic merit, modular rank, supermodularity; exact tests | Algebraic argument reconstructed, finite analogues tested |
| C-004 | Approx.exists_packing | Matrix-unit and inverse identities; finite exact tests | Algebraic argument reconstructed, model existence conditional |
| C-005 | IndexedApproximation.exists_final and exists_best | Source examination of filters, reachable degree envelope and finite-sum bound | Optimal-degree ultralimit reconstructed in U-002; IndexedApproximation application still pending |
| C-006 | IndexedApproximation.stages and Final.pure | [Conditioning audit](conditioning/PROOF_AUDIT.md), 11,451 finite checks | Stage induction/covariance elimination conditionally reconstructed; final purity and slope proof reconstructed in C-010; kernel replay pending |
| C-009 | Cut.J.err, Cut.J.rk_down, Cut.sum_rk_down, Cut.le_sum_induce, Cut.le_sum_down | [Tilted pieces audit](tilted_pieces/PROOF_AUDIT.md), 28 source modules and 73,136 exact finite checks | All five reconstructed under explicit Lin/Ranked/Deg/Sited/Symmetric and cut hypotheses; no decisive gap identified; original model existence and kernel replay pending |
| C-007 | subDegree_le_of_near, near_tens, subDegree_tens | [Product slopes audit](product_slopes/PROOF_AUDIT.md), 219,761 exact finite checks including non-coordinate subspaces | Conditional mathematical reconstruction; no decisive gap identified; kernel replay pending |
| C-010 | Final.pure; Final.both_le; ProductSlopes auxiliary corner, heavy and ramp lemmas | [Product slopes audit](product_slopes/PROOF_AUDIT.md), 38 pinned source modules; all import lists matched | Conditional reconstruction under Exact/Final and earlier dependencies; no circular tensor degree assumption found; model existence and kernel replay pending |
| C-008 | FirstChargedBitModelsExist; Seed.claim through Cube construction | [First models audit](first_models/PROOF_AUDIT.md), 183 pinned modules and 518,584 exact finite checks | Main existence chain and key identities reconstructed conditionally; full planar-crossing, cost, lattice/height and limit lemma replay pending; no decisive counterexample identified |

| U-001 | UltraOn.exists_sited; Null.exists_quotient | [Ultralimit audit](ultralimits/PROOF_AUDIT.md), 15 local modules, finite quotient/relations/site tests | Conditional construction reconstructed, no decisive gap identified; kernel replay open |
| U-002 | TestsBoundedBy.exists_best | [Ultralimit audit](ultralimits/PROOF_AUDIT.md), 18 local modules, exact diagonal/envelope/fibre tests | Conditional construction reconstructed, no decisive gap identified; application and kernel replay open |

A mapped or tested claim is not a statement of general mathematical validity. No local Lean kernel results are available yet.
