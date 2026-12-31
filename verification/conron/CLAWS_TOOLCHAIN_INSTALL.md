# CLAWS toolchain installation — 2026-12-30

## Operator-reported evidence

The operator completed the resumed download of `lean-4.37.0-rc2-linux_aarch64.tar.zst` on CLAWS. The resumed transfer started at byte 461373440, transferred a reported 193.4 MiB in 27:03, and exited successfully. The archive passed `sha256sum -c` against the pinned release digest:

```
84b96ca8e0575f60294697b828aec80dd9f65f66e0c6025938d3add7e07b0048  lean-4.37.0-rc2-linux_aarch64.tar.zst
lean-4.37.0-rc2-linux_aarch64.tar.zst: OK
```

Extraction then completed and the operator's `find` reported these files under `tools/lean-4.37.0-rc2-linux_aarch64/bin/`:

- `leanchecker`
- `lake`
- `lean`
- `con-ron`
- `con-leche`

This establishes successful archive integrity checking and reported binary presence, not execution or proof verification. The agent could not authenticate a separate remote shell due to its own network restriction. No benchmark or original-export checker verdict is yet recorded. Next: run the pinned CLAWS pilot with 10 GiB hard memory limit, no extra swap, 600% CPU quota, and 10 million complete original NDJSON lines after authenticating the complete compressed export. See `CLAWS_PILOT.md`.
