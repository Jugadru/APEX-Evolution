# AGL REV14 — bounded identity pool, pass visibility and hysteresis

Actual native local and independent stored evidence audit, 2026-12-09. APEX_AGL-003.3_REV14_evidencias.zip SHA256 da42e9e21d88b9bfe08b55475988cb0ace66da04030ca952b3bc72eafb047ea6, 1383 files, 34155777 bytes, CRC PASS; source REV13 SHA256 72a3ba956488f28d5bfe1689098d36ef0428179bba6583e8cf1f2c72d44a565f. Source CI 48365363291 exact REV13: minimal operator 108/108, A/A 162/162, separable PBR 108/108, spatial 69156; old directional six PBR failures retained. Fresh local 108/108 PBR, 324/324 A/A, 49387 indexed vertices, unchanged spatial sample domain/bank hashes. New scoped mixed CI https://github.com/Jugadru/apex-asset-factory/actions/runs/48383954041 commit ef87501b0c257f04d975499c70951dd705669729 queued; no claim of completion. Performance candidate not committed. No asset publication, merge, promotion or weight retraining.

## AGL-POOL-17 — Immutable identity pool with active and retention budgets
Status: SCOPED; tags identity, memory, pooling, mesh.

Evidence: REV14 actual six original models, 40-car nine passes: 2202 misses, 17616 hits, 21152544 logical bytes peak at 24 MiB retention; 8 MiB retention 13258 misses, 6560 hits, 12438 evictions. 24 MiB variant 45/45 exact historical and A/A; 8 MiB trial exact historical.

Limits: Still 2202 simultaneous copies, not VRAM or GPU allocator proof; 8 MiB trial enclosing call timeout after complete native receipt, no repeat. Valid only with immutable source mesh RID and stable ID.

Reuse: Pin active entries, evict only unpinned, enforce active and retention budgets separately, compare exact coverage and IDs, invalidate cache on source revision.

## AGL-POOL-18 — Cache invariant attribute accounting on immutable mesh keys
Status: SCOPED; tags identity, cache, performance.

Evidence: REV14 fast pool on 10/20/40 mixed grids twice, 135/135 historical and 135/135 A/A, 27 groups, 375243 pixels zero coverage or association errors. Warm setup medians 41.167->9.8595 / 75.6985->16.3735 / 151.911->25.9505 ms vs REV13.

Limits: Timing different sessions, small grids concurrent correctness runs; 20-car warm outlier 165.625 ms; no paired timing or physical GPU claim. Peak count unchanged.

Reuse: Calculate payload once per immutable source, verify native arrays when constructing, do not perform repeated readbacks on every cache hit; measure cold and warm paths separately.

## AGL-VIS-19 — ReflectionProbe positive control with explicit capture/receiver masks
Status: SCOPED; tags visibility, reflection, culling.

Evidence: Godot 4.7.2 Compatibility, original 2012 LOD1 outside primary camera, source layer2, receiver layer1, probe cull_mask2 reflection_mask1, fresh UPDATE_ONCE probe. Marker 1781, emissive car 916, original PBR car 869 pixels differ on exclusion; restore/repeat exactly equal.

Limits: Controlled single probe fixture, no general visibility certificate. Earlier ReflectionProbe null result retained; cannot infer arbitrary reflection or shadow safety.

Reuse: Use independent pass masks, positive contributor and probe-off controls, wait for capture completion, preserve contributors conservatively when uncertain.

## AGL-ADAPT-20 — Hysteresis correctness is not performance qualification
Status: NEGATIVE_CONTROL; tags performance, multimesh, hysteresis, qa.

Evidence: Actual 8-step [1,3,4,3,2,3,4,1] enter>=4 exit<=2 16/16 visual comparisons to forced nodes. 8-run five-size ABBA/BAAB 80 receipts/80 repeat images; 20-car articulated P95 64.9495->136.191 ms; 40-car 82.0265->96.917 ms, both blocks worse.

Limits: Software wall cadence, historical 12 samples P95=max; architecture comparison not isolated hysteresis overhead. No performance approval.

Reuse: Keep correctness separate from timing; test load transitions and all five loads; do not promote this policy or tune to exposed cases without independent validation.

## Replay
Use local REV14 evidence and `python audit_rev14.py DATA_DIR` with exact REV13 ZIP and CI archives. Native sources and replay instructions in local package. Distinguish archived receipt audit from fresh native test; no production, art fidelity, collision or physical GPU approval. Preserve old directional failures and rejected hysteresis. Prior AGL cards linked from PR #27.
