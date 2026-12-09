# AGL REV15 — shared diagnostic geometry, native ABI and tail latency

Actual local Godot 4.7.2 Compatibility/llvmpipe experiments and stored audit, 2026-12-09. Source REV14 SHA256 da42e9e21d88b9bfe08b55475988cb0ace66da04030ca952b3bc72eafb047ea6. New APEX_AGL-003.3_REV15_evidencias.zip: SHA256 afa25a8ad1811d876dfc70cb539a07d94c4f0a01bdfffd1bb33c2d8e2cf7c6e9; 1598 entries, 37662364 bytes, CRC PASS, 1596 manifested files. Independent audit_rev15.py executed PASS. No GLB, raw texture bank, binary or credentials published here. Source CI 48383954041 exact SHA ef87501b0c257f04d975499c70951dd705669729: mixed-grid and exact-controls PASS; old directional comparator FAIL 8 PBR cases. Source receipts checked, not remote re-rendered. Local PBR 108/108, 49387 indexed vertices, 69156 support inherited by unchanged banks/domain. ReflectionProbe three positive controls repeated (1781/916/869 changed pixels; restores exact). New shared diagnostic CI 48414050858 commit 692f5502de5b4bd340dd45083345c02444780a4d; result pending at first query. No merge/promotion/AGL-003.4.

## AGL-ID-21 — Shared diagnostic geometry with fragment-only material identity
Status: SCOPED; tags identity, mesh, rasterization, memory.

Evidence: REV15 six-model mixed 10/20/40, two runs each: 135/135 historical exact, 135/135 A/A, 27 groups, 375243 pixels with coverage and ID provenance. 328 shared diagnostic RIDs for 2202 references at 40 (85.10% fewer distinct resources), zero new per-car identity meshes. Regular per-car material mode<0, unchanged vertex program.

Limits: Node diagnostic submission still 2358 draws; full existing diagnostic meshes and 40 materials remain. No VRAM or physical GPU claim. New independent CI 48414050858 pending.

Reuse: Preserve exact vertex path, compare all passes and coverage, verify RID reuse; keep qualified REV14 pool fallback. Never infer raster equivalence from ID decoding alone.

## AGL-ABI-22 — Version-pinned C++ GDExtension RenderingServer transform transport
Status: SCOPED; tags cpp, gdextension, buffers, abi.

Evidence: Exact Godot 4.7.2 generated API/header; native ptrcall bulk and individual writes restore 39360 recorded transforms across six datasets, 6/6 byte-exact. Final control perturbs translation before every timed write and verifies mismatch before/identity after. Bulk 8.436–17.438 us vs direct 166.968–273.366 us with prebuilt buffers and force_sync.

Limits: LOD datasets identical within family; no mesh attached, no frame rendering, force_sync not physical GPU timing. Extension not integrated. Early singleton access crashed and wrong Basis layout failed; delayed runtime load and row layout corrected.

Reuse: Pin exact API, check singleton and method hashes, validate ABI sizes/layout, use changed-buffer controls before readback, free RID and separate packing/submission/frame costs.

## AGL-FILTER-23 — Two-axis filtering without owned-chart albedo coverage is insufficient
Status: NEGATIVE_CONTROL; tags filtering, pbr, negative-control.

Evidence: REV15 tail-only separable alternative, six original GLBs: 100/108 PBR, 270/270 unchanged non-lit control captures; eight failures at scale4 view1, matching old directional failure locations. Qualified coverage candidate re-run 108/108, 324 historical and 324 A/A, max MAE 5.525782 and P95 31.

Limits: Empirical six original pairs on Compatibility/llvmpipe, not general proof about all quadratures. Old directional gate remains FAIL. 69156 spatial controls inherited through unchanged banks/tap domain.

Reuse: Ablate channels without replacing thresholds, retain independent coverage bank, preserve failed receipts; no approval by substituting candidate results for comparator.

## AGL-LATENCY-24 — Direct per-instance writes versus bulk transport and frame tails
Status: NEGATIVE_CONTROL; tags latency, benchmark, renderingserver.

Evidence: Actual REV15 ABBA/BAAB five sizes 1/5/10/20/40, 80 grid receipts, 960 raw samples, 80 repeat images. Compact vs isolated indexed direct: 40 wheel median 93.1015->89.1005 ms but P95 104.216->108.082 (both blocks worse); 20 wheel P95 66.052->78.0785. Direct update median 313 us at 40.

Limits: 12 samples makes P95 observed max; renderer architecture differs, not isolated API A/B. llvmpipe cadence, no GPU timer. Cannot claim improvement from C++ microbenchmark.

Reuse: Record raw per-frame samples and per-block directions, test all loads; distinguish CPU update and queue sync from actual render cadence. Prefer bulk as experiment, qualify end-to-end before adoption.

## Reproduction and limitations
Use exact authorized REV14, REV10 original CI archives and REV15 ZIP README. Run python audit_rev15.py DATA_DIR for stored evidence; native scripts for actual replay, ABI probe requires exact generated interface and local REV10 transform fixtures. Source CI: https://github.com/Jugadru/apex-asset-factory/actions/runs/48383954041. New CI: https://github.com/Jugadru/apex-asset-factory/actions/runs/48414050858. No new artistic/physics/physical GPU/production qualification. Operational memory, not weight retraining. Prior cards from PR #33 imported by immutable source references only.
