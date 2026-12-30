# Foundations and verification methodology

Each claim must name the exact upstream declaration, pinned commit, mathematical hypotheses, conclusion, proof dependencies, and evidence. Separate module import closure, actual declaration-level axiom dependencies, independently checked mathematics, finite analogues, independent kernel replay, and semantic equivalence to conventional mathematics.

Use a reproducible test with exact arithmetic when possible. Record domains, counts, negative controls, scripts, outputs and limitations. A passing finite test does not establish a universal or infinite-dimensional statement; an absence of source-level `sorry`, `admit` or `axiom` markers is not a kernel-level axiom report. Do not modify upstream proofs to make an audit pass. Experimental alternative statements or repairs must be explicitly separate.

For each proof, trace every explicit and implicit hypothesis, particularly typeclass instances. Check whether existential objects are constructed or assumed, whether limiting arguments preserve all required structure, and whether the conclusion translates into the claimed classical result. Record counterexamples or gaps precisely and distinguish them from unresolved proof obligations.

Baseline: 2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474. Source-level audit boundary: upstream GaussianModel imports, with Mathlib external. Standard Lean axioms in the external comparator report are propext, Classical.choice and Quot.sound; local axiom lists remain unexecuted.
