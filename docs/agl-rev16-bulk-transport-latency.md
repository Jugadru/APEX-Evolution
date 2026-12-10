# AGL REV16 — native bulk submission and frame tails

Actual local Godot 4.7.2 Compatibility/llvmpipe and stored audit, 2026-12-10. Source REV15 SHA256 afa25a8ad1811d876dfc70cb539a07d94c4f0a01bdfffd1bb33c2d8e2cf7c6e9; APEX_AGL-003.3_REV16_evidencias.zip SHA256 a3e3a6c3241fb5c3a44150a67b4c28c9dd62233dc4bc1ec6a86896efea3bb82b, 1567 entries, 37431268 bytes, CRC PASS, 1565 manifested files. audit_rev16.py PASS. Five hosted receipt archives from CI 48414050858. No new renderer CI or branch; experimental C++ local only. No GLBs, raw banks, binaries or credentials published. No merge/promotion/AGL-003.4.

## AGL-ABI-25 — Same-architecture native bulk submission comparison
Status: SCOPED; tags cpp, gdextension, buffers, renderingserver.

Evidence: REV16 actual 2012 LOD1 ABBA/BAAB: 80 grid receipts, 960 samples, 80 grid images exact; same indexed isolated shader, geometry, GDScript packing, hysteresis. C++ forwards RID/PackedFloat32Array through static class method and pinned ptrcall. Two-transform changed-buffer readback PASS. Six mixed runs: 135 historical + 135 A/A, 27 groups, 375243 ID pixels, 328 shared RIDs.

Limits: Dynamic ClassDB bridge overhead included; no native packing/SIMD or allocation-counter result; llvmpipe not physical GPU. P95 performance not qualified.

Reuse: Isolate only submission API, preserve exact visual and transform controls, avoid claiming native frame gains from microbenchmarks.

## AGL-TAIL-26 — Short and longer tail-latency protocols with incomplete-run accounting
Status: NEGATIVE_CONTROL; tags latency, benchmark, scheduling.

Evidence: REV16 12-frame ABBA: 20 wheel P95 57.6745->83.3075 ms both blocks worse; 40 wheel 81.642->90.535 ms, block directions disagree. Separate 120-frame per-mode long40 GD then C++ P99 wheel 94.925->79.460, 480 frames total, same images. Initial long GD run timed out after 8 configurations, 960 samples retained as incomplete. 20-car C++ static max156539 us despite 1 us update; 40-car GD static max175903 us with 1 us update.

Limits: 12-frame P95/P99 are maximum. Longer40 only one run each, not balanced, no completed long five-size A/B; no scheduling/driver root cause, no GPU fence/timer; allocation/SIMD optimization NOT_RUN.

Reuse: Keep short historical protocol, use balanced long samples with raw timings and partial-run labels; measure per-phase costs before causal attribution.

## AGL-FILTER-27 — Half-coverage albedo ablation retains failure despite improved score
Status: NEGATIVE_CONTROL; tags filtering, pbr, negative-control.

Evidence: Actual six GLBs: equal blend of isolated tail and owned-chart coverage albedo, unchanged ORM/RG8 and taps: 105/108 PBR, 270 nonlit controls exact. Scale4 view1 cross failures 2012 L1/L2 P95 34, Endurance L1 36.9. Full coverage 108/108, max MAE 5.525782/P95 31. CI 48414050858 old directional 100/108.

Limits: No proof full coverage only solution; comparison scoped to six originals. Old directional gate stays FAIL. 69156 spatial checks inherited, not rerun.

Reuse: Retain original thresholds and rejected evidence; never replace old comparator score with qualified candidate.

## AGL-QA-28 — Independent qualification of shared diagnostic geometry
Status: SCOPED; tags identity, qa, provenance.

Evidence: CI 48414050858 exact SHA 692f5502de5b4bd340dd45083345c02444780a4d mixed-grid and exact-controls PASS, shared 135 historical/135 A/A, 27 groups, 375243 ID pixels, prior pool and ReflectionProbe PASS. Local REV16 six original models 108 PBR/324 historical/324 A/A, 2115220 IDs, 49387 indexed vertices; three ReflectionProbe positives repeated 1781/916/869 pixels and exact restores.

Limits: Remote evidence receipts only, not remote images re-rendered; three native jobs still fail old directional. REV16 C++ no new remote CI. No physical GPU, production or artistic certification.

Reuse: Separate per-stage PASS from global failure; preserve pool fallback and historical evidence; no merge/promotion.

## Reproduce
Use authorized exact REV15 and original CI archives; extract REV16 ZIP and run python audit_rev16.py DATA_DIR; native reproduction commands in README. Source CI https://github.com/Jugadru/apex-asset-factory/actions/runs/48414050858. Operational knowledge, not AI weight retraining. Prior AGL cards from PR #39 indexed by immutable reference.
