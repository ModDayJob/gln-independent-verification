/- Pinned GLN commit: 2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474.
   Diagnostic source only; not locally elaborated or kernel checked.
   Run: lake env lean AuditChargedBits.lean in the pinned checkout.
-/
import GaussianModel.Foundations.Assembly.RiemannHypothesis

open GaussianFoundations
open GaussianFoundations.TestsBoundedBy

-- The concrete inferred instances, not merely their conditional projections.
def auditFirstChargedBitModels : FirstChargedBitModelsExist := inferInstance
def auditChargedBitModelsWithSwaps : ChargedBitModelsWithSwapsExist := inferInstance
def auditChargedBitModels : ChargedBitModelsExist := inferInstance

#print axioms auditFirstChargedBitModels
#print axioms auditChargedBitModelsWithSwaps
#print axioms auditChargedBitModels
#print axioms exists_tensorDegreeStructure_hasSum_le
#print axioms IndexedApproximation.exists_final
#print axioms IndexedApproximation.exists_limit
#print axioms IndexedApproximation.exists_kept
#print axioms IndexedApproximation.Final.cov_eq_zero
#print axioms IndexedApproximation.Final.pure
#print axioms IndexedApproximation.local_val
#print axioms IndexedApproximation.harmless_val
#print axioms IndexedApproximation.stages
#print axioms exists_best
#print axioms exists_optimal
#print axioms Approx.exists_packing
#print axioms Approx.exists_action
#print axioms Operators.hasUnits
#print axioms exists_operators
#print axioms Action.exists_steps
#print axioms Action.exists_charges
#print axioms subDegree_le_of_near
#print axioms subDegree_tens
#print axioms near_tens
#print axioms Cube.initialChargedBitModelsExist_of_seedClaim
#print axioms Cube.InfiniteSiteLimit.exists_initialChargedBitModel_of_fibres
#print axioms Seed.claim
#print axioms Join.weilBound
