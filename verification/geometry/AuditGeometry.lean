/- Audit protocol for constantterm/gln commit 2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474.
   This file was authored against source, but NOT locally elaborated: Lean is unavailable.
   Run after building the pinned imports, inside the isolated checkout.
-/
import GaussianModel.Foundations.Assembly.RiemannHypothesis

open GaussianFoundations

-- Concrete constructions, rather than merely the typeclass projections.
noncomputable def auditGraphHeights {L : Lin} [World L] [Sheaves L] [Places L]
    [RegularDivisors L] {Z : Flow} (c : Curve L Z) [MovingDivisors c] [Graphs c] :
    GraphHeights c := inferInstance

noncomputable def auditGraphBoxes {L : Lin} [World L] [Sheaves L] [Places L]
    [RegularDivisors L] {Z : Flow} (c : Curve L Z) [MovingDivisors c] [Graphs c] :
    GraphBoxes c := inferInstance

#print axioms auditGraphHeights
#print axioms auditGraphBoxes
#print axioms Heights.count
#print axioms Heights.Alphabet.ht_span
#print axioms Heights.IsKernel.tendsto
#print axioms Heights.IsKernel.ht_le
#print axioms Heights.words_tend
#print axioms Boxes.Rules.thin_of_levels
#print axioms Boxes.IsEven.thin_lipschitz
#print axioms Boxes.exists_boxes
#print axioms Curve.exists_bump
#print axioms Curve.boxes
#print axioms Curve.area_le
#print axioms Curve.Periodic.sum_conditions_le
#print axioms Curve.exc_top_multiples_sup_le
#print axioms Curve.bezout
#print axioms Curve.IsBump.crossings
#print axioms Orbits.crossings_of_bezout
#print axioms Cube.InfiniteSiteLimit.exists_initialChargedBitModel_of_fibres
#print axioms EquivariantLimit.exists_equivariantLimit
#print axioms Join.weilBound
