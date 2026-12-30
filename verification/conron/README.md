# Con-ron capacity recovery — 2026-12-30

Primary record: Andrew Sutherland, https://math.mit.edu/~drew/gln/ (15:40 UTC update, Dec 30), pinned to GLN commit 2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474. See also https://leanprover.github.io/lean-kernel-arena-beta/checker/con-ron/ (32-bit expression handles) and https://github.com/leanprover/lean4export/blob/master/format_ndjson.md (export format 3.1.0).

## Observed external results, not our runs

Six of eight external checks passed; neither con-ron check returned a verdict. Both v4.37.0-rc2 runs returned exit 2 with `declined: arena: expr constructor at capacity`. Earlier v4.36 declined on an unsupported reflexive inductive member; upgrading resolved that distinct obstruction. The checker uses bounded per-constructor expression arenas; more RAM alone does not remove an address/index limit. Do not infer the exact bit allocation or constructor capacity without inspecting the specific pinned implementation. The latest prefix probe accepted 1,178,000,000 of 1,714,615,667 NDJSON lines and 1,662,498 of 2,314,919 declarations (71.8167%); a larger prefix at 1,232,000,000 lines declined. Thus 652,421 declarations remain outside that accepted prefix. Prefixes are not theorem statement comparisons, and an arbitrary suffix is not a self-contained export. The full solution is 99.7 GB unpacked / 12.2 GB compressed. MIT's machine had 1.5 TB RAM. The independent comparator passed after an allocator tuning, with the same challenge/config/export/kernel; this is separate from con-ron's representation capacity.

## Remedy, phase A: complete dependency re-export by roots

Split the **requested declaration roots**, not raw NDJSON by bytes or line count. For each group S, re-export the complete closure of S in the original solution project; independently export the same roots from Challenge in a Mathlib-only environment. Never replace a definition or theorem with an axiom to shrink an export. Keep mutual inductive blocks intact via the exporter. Every shard receives the permitted axioms and comparator built-ins as additional roots. A fresh checker invocation gets a fresh arena. Both kernel-only and paired comparison must pass; a capacity decline is a non-verdict, not a rejection or a pass.

If D(n) denotes every declaration reachable from root n, then union over groups of union over n in S of D(n) equals union over all roots of D(n). This is the intended dependency proof of coverage **provided the pinned exporter includes exactly all transitive dependencies and the compiled environments match the original audited environments**. Built-ins are repeated in every group; no missing roots allowed. Re-exports are NOT the original MIT binary export slices; their declarations need provenance and a canonical comparison against the published original if reporting full original-export coverage. Proof root coverage does not itself establish byte identity. No change to checker logic is proposed.

Initial grouping: 29 singleton top-level Results theorems + 30 batches of auxiliary theorem roots (up to 128), total 59 pairs. Counts are a planning heuristic, not measured expression counts: any singleton's closure might itself overflow. Split an overflowing multiroot group in two; a singleton overflow is an explicit blocker requiring a larger verified arena or a separately justified decomposition. Do not substitute axioms, edit proofs, remove dependencies or artificially declare success.

## Executable preparation

Run from the pinned verification branch repo root (comparator.json is the original pinned config):

```sh
python3 verification/conron/shard_runner.py plan comparator.json /path/to/plan.json
python3 verification/conron/test_shard_runner.py comparator.json
```

The 3,858 names and allowed axiom set were fetched from GitHub at the exact pinned commit. Their comparator.json SHA-256 is ed38cb3f4b485b1110c11b77529d609d00f75b31283bc1e75ced2452e8e7b18e, identical to MIT's published hash. 33 repeated roots: 3 axioms + 30 built-ins (MIT names-Results.txt). The full plan is reproducible from config; plan_summary.json is a compact boundary inventory, not the full plan. The local executed tests in test_run.txt checked real config coverage, hash rejection, grouping, splitting, and exit-code classifications. They did not run Lean.

Use three mutually isolated roles: original build host, independently prepared Mathlib-only challenge build host, and check host receiving only exported NDJSON, manifests and hashes, plus independently acquired checker. Build using Lean v4.34.1, matching Mathlib release and lean4export tag v4.34.0. For each shard ID, e.g. s0000:
 
```sh
# On original build host:
python3 shard_runner.py export plan.json s0000 solution /path/to/pinned-gln /path/to/output
# On independent challenge host (Challenge.lean and matching project already built):
python3 shard_runner.py export plan.json s0000 challenge /path/to/mathlib-only-project /path/to/output
# Transfer both exports and manifests into same s0000 subdirectory on isolated checker.
# Acquire correct con-ron binary (Lean v4.37.0-rc2); record release/version hash.
python3 shard_runner.py check plan.json s0000 /path/to/output --checker /path/to/con-ron
# Capacity decline on a multiroot shard:
python3 shard_runner.py split plan.json s0029 plan-split.json
```

Script requires empty export stderr, producer format 3.1.0 and Lean version 4.34.1, records hash/size and logs, validates transport hashes and dispatches separate kernel and compare processes. Preserve stdout, stderr and verdict JSON. Run one pair at a time until measured RAM/disk usage is known. The host operator must enforce isolation externally and attest the exact source, build commands, exporter version and checker digest. Manifest hashes are integrity checks, not signatures or independent proof of provenance. The runner does not perform a separate permitted-axiom comparison (MIT's comparator did), does not parse NDJSON declarations to independently prove coverage against original export, does not establish the mathematical meanings of the statements, and does not certify checkers. Additional checks: run Lean comparator per shard with a config restricted to the same theorem names and same axiom allowlist; use verified-root coverage and original export canonical declaration inventory; retain the original unchanged.

## Actual local blocker and status

No con-ron, lean, lake or elan available in this workspace; shell DNS request to math.mit.edu failed (curl exit 6). No 99.7 GB export was downloaded. Local git CLI account token was invalid; the authorized GitHub connector remains available. There is no local kernel verdict and no full-export coverage. This is a reproducible recovery protocol and tested planner, not a completed con-ron run. No cloud instance or large download was launched.

Next: build or obtain the exact toolchain on a network-enabled machine, run s0000 and a smaller auxiliary pilot, establish memory/storage and arena density, then expand until all theorem roots are covered or an indivisible shard declines. For validating the **original** MIT export without rebuilding, a future dependency-preserving extractor must index Name/Level/Expr records, declaration signatures and values, include recursive block/constructor/recursor dependencies and preserve or remap references without weakening them; compare canonical declarations to a trusted full inventory. Naive split -b is invalid. If single-root closures overflow, widening con-ron handles changes the checker representation and requires independent review and regression checks against its verified refinement.
