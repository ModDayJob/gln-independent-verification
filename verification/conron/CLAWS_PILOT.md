# CLAWS pilot: original export, resource-limited con-ron

**Status: prepared; no remote checker run yet.** The user's Linux ARM64 host (Apple M2 Max, 12 CPU cores, 62 GiB physical RAM) showed 20.06 GiB MemAvailable, 36.20 GiB Shmem, about 4.74 GiB in swap, and 98–99% CPU idle on 2026-12-30. Standard tmpfs listings, System V shared memory and Ollama's active model list did not account for the large Shmem allocation. The user will dedicate CLAWS to the two con-ron investigations; this does not prove that the shared memory has been freed. Internet connectivity was confirmed by the user. SSH from our tool environment was denied before authentication. No remote process has been launched by this agent.

The pilot uses MIT's compressed original solution artifact and published SHA-256 digest, not a re-export of upstream proofs. Source: https://math.mit.edu/~drew/gln/ (commit 2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474). The checker version is the pinned official ARM64 Lean v4.37.0-rc2 release; the recorded release-asset SHA-256 was obtained by the user via GitHub release metadata. The script checks the archive and records the extracted checker binary digest; this is not a binary-reproducibility attestation.

## First run

On CLAWS, from ~/GLN-Verification, with the verified release archive and extracted con-ron in tools:

```sh
cd ~/GLN-Verification
CHECKER=$(find "$PWD/tools" -type f -name con-ron -print -quit)
test -n "$CHECKER" || { echo "Con-ron not found; complete toolchain extraction first."; false; }
python3 claws_pilot.py --checker "$CHECKER" --memory-gib 10 --cpus 6 --prefix-lines 10000000
```

The script checks effective cgroup v2 memory.max, memory.swap.max and cpu.max before starting the download, and again before starting the checker. It fails closed if a user scope cannot enforce the restrictions. It downloads or reuses a compressed 12.2 GB original export, authenticates the full compressed file, retains exactly ten million complete NDJSON lines as a new prefix without expanding the full 99.7 GB on disk, and records its exact digest. The prefix is not an arbitrary dependency-splitting algorithm. The source report establishes that complete prefixes can be checked independently. Only the expected early decoder termination is tolerated after extracting the requested number of complete lines from the authenticated archive.

The checker is run alone inside a user systemd scope with MemoryMax=10G, MemorySwapMax=0 and CPUQuota=600%; the host must have at least 4 GiB additional MemAvailable before starting. The CPU quota is equivalent to six full logical CPUs, not core affinity. Logs record the actual limits, GNU time -v, checker output, cgroup memory events and host resource snapshots. The pilot does NOT claim that the selected prefix is a proof of any named challenge theorem. A pass is only a prefix kernel acceptance. It cannot be used as a statement-comparison pass because the remaining challenge theorems may be absent.

If the preflight fails, inspect its output and fix delegation; do not remove the memory protection. If the 10M-line kernel passes, repeat with --prefix-lines 50000000 subject to available RAM, and compare maximum RSS and memory.peak. If memory has actually become available, the operator can explicitly increase --memory-gib (max 48 GiB; 4 GiB reserve). Do not run both consumers in parallel. The entire compressed solution is retained once, so no re-download is necessary.

## Reporting

At the command's end, return the JSON summary it prints (including time_verbose), plus checker stdout/stderr if nonempty. Preserve the original logs. A decline from arena capacity, a cgroup OOM, terminated execution, an ordinary nonpass and an actual prefix pass are separately recorded. If the scope is killed before writing a worker verdict, report no verdict. Return the failing preflight log if no run starts.

The next stage, complete con-ron kernel and statement-comparison verification, needs dependency-closed shards that preserve original definitions/proofs and coverage, or a suitable independently reviewed larger arena. The earlier shard plan is for dependency re-export from built environments. The present prefix pilot does not implement direct extraction of arbitrary dependency-closed subsets of the original export and should not be confused with that future task.

Local preflight tests use synthetic NDJSON lines and Zstd, test exact prefix bytes/hash, detect truncated or short data, distinguish status outcomes and check cgroup command properties. Actual Linux cgroup enforcement and the actual con-ron checker have not yet been tested by this agent; CLAWS logs are required.
