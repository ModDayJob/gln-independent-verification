# GLN independent mathematical verification

This is a research audit, not a claim to have established the announced results. Upstream: [constantterm/gln](https://github.com/constantterm/gln). The audited source baseline is **2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474** (December 2026). The fork's main branch is unmodified upstream main; verification and experimental start from the audited source commit. No original proof is modified by this project.

## Research record
- [Methodology and foundations](verification/FOUNDATIONS.md)
- [Claim register](verification/CLAIM_REGISTER.md)
- [Findings](verification/FINDINGS.md)
- [Open questions](verification/OPEN_QUESTIONS.md)
- [Geometric height and crossing audit](verification/geometry/)
- [Charged-bit model audit](verification/charged_bits/)
- [Ultralimit and optimal-degree audit](verification/ultralimits/PROOF_AUDIT.md)
- [Con-ron capacity recovery](verification/conron/README.md)
- [SHA-256 manifest](verification/SHA256SUMS)

## Reproduction
From the repository root, run:
```sh
python3 verification/geometry/gln_height_exact_tests.py
python3 verification/charged_bits/gln_charged_bit_exact_tests.py
python3 verification/ultralimits/exact_tests.py
python3 verification/ultralimits/henkin_tests.py
(cd verification && shasum -a 256 -c SHA256SUMS)
```
The tests use finite exact-arithmetic analogues and Python's standard library. The logs reflect the December 30, 2026 runs. They do not certify the abstract infinite-dimensional existence theorems. The Lean diagnostic files were prepared but not locally elaborated or executed. After building the pinned upstream dependencies with the repository's toolchain:
```sh
lake env lean verification/geometry/AuditGeometry.lean
lake env lean verification/charged_bits/AuditChargedBits.lean
lake env lean verification/ultralimits/AuditUltralimits.lean
```
Record the actual compiler version, exit code, full output and axiom results before reporting a successful kernel replay.

The import graphs are source-module closures, not exact compiled declaration graphs. External verification of the author’s challenge is recorded at https://math.mit.edu/~drew/gln/; it does not replace a local replay or a semantic audit.
