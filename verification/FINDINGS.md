# Findings — 2026-12-30

## Geometry
The independent exact finite tests in geometry/ passed. They cover import-graph checks, height exchange, graph-height scaling, rank-lattice identities, order statistics, binomial deficits, pruning, box-model arithmetic and crossing scaling. They do not establish geometric existence or the full crossing theory. The source dependency graph and original execution log are preserved unchanged.

## Charged bits
The theorem in HiddenVariables.lean assumes Approx, Good, Err A.L 0, and Rules.HasUnits. It constructs a World and action with no increase in the weighted nonnegative kernel-defect sum. It does not itself establish existence of the starting model.

Key reconstructed mechanisms:
- Finite partial-sum bounds control nonnegative infinite sums; equality through a limit is not required.
- Positive quadratic rank coefficient beta forces symmetry locality: for an optimal X and symmetry g, supermodularity and rank modularity yield 0 <= -beta*(rank(X+gX)-rank(X))^2.
- Matrix units E_ij E_kl = delta_jk E_il and sum E_ii=1 give inverse packing maps y -> (E_oi y)_i and (x_i)_i -> sum E_io x_i.
- Conditioning satisfies weighted rank deviation sum zero, leaving a nonnegative quadratic variance term; the full covariance elimination and stronger slope step still require independent review.
- Degree and height signs in the final model are h(X)=-dg(0,X), vol(D,X)=dg(D,X)-dg(0,X).

The original charged-bit suite logged 181,580 passing assertions. One labelled bad-matrix-unit negative control is trivial and is not substantive evidence. Exact tests are finite analogues, not Lean replay. No decisive contradiction was identified in the examined algebraic mechanisms; no proof of the classical generalized Weil bound is claimed.

External comparator verification: https://math.mit.edu/~drew/gln/ (report 2026-12-30: six of eight passed, two no verdict, none rejected; scoped to the challenge statements).
