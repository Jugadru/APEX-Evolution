# AGL REV13 — diagnostic streams, pass visibility and latency

Actual local native experiments, 2026-12-09. Source REV12 archive d24e7b740f141bfcae9715a1f278976dd207c16dade19084fd8cc2610f45bdc0; new APEX_AGL-003.3_REV13_evidencias.zip SHA256 72a3ba956488f28d5bfe1689098d36ef0428179bba6583e8cf1f2c72d44a565f, 1393 files, 29169937 bytes, CRC PASS; 1391 manifested files. Independent stored audit executed PASS. Local source assets remain authorized/private; no mesh, texture or binary uploaded to this repository. Godot 4.7.2 ed1daf0bf, Compatibility software renderer. 108/108 original PBR gates, 324/324 individual A/A, 49387 indexed vertices, 69156 spatial controls inherited by unchanged sample domain/bank hashes. New CI 48365363291 commit 0de3e733fa6301a9803f7521c91773abff761b73: exact-controls PASS; native baking in progress at last query. CI scopes single-model operator, not full mixed pipeline. Old directional failure retained. No merge/promotion/AGL-003.4; no weight retraining.

## AGL-ID-13 — Minimal diagnostic attribute streams with on-demand lifetime
Status: SCOPED; tags identity, mesh, diagnostics, memory.

Evidence: REV13 actual six-model mixed grids: 27/27 groups, 375243 common ID pixels, zero coverage/mapping differences; 135/135 historical exact and 135/135 A/A. Position, index and CUSTOM0 retained; unused normal/tangent/UV0/UV2/CUSTOM1 dropped from car-ID copies only. Peak logical arrays 57414048 -> 21152544 bytes (-63.16%); 54/54 separate single-model fixture cases, 2115220 pixels.

Limits: Peak 2202 meshes and 2358 draws still possible; 35.866–185.863 ms setup across two trials; no physical VRAM or allocation-free guarantee. Full mixed CI pending; use on-demand diagnostic only.

Reuse: Keep original diagnostic shader, native readbacks, exact mask/ID regression and release logical references after capture. Do not alter PBR geometry.

## AGL-ID-14 — Instance parameter transport is not rasterization equivalence
Status: NEGATIVE_CONTROL; tags identity, rasterization, multimesh.

Evidence: REV13 shared-identity shader: log 8482 ERROR entries; node path 49076 different pixels; MM and adaptive each retained one coverage mismatch although draws reduced to 351.

Limits: Observed on pinned Compatibility/llvmpipe fixture, not universal failure of Godot instance uniforms. Exit 0 was insufficient.

Reuse: Require clean native logs, exact coverage and decoded identity, not draw-count improvement or successful process exit.

## AGL-VIS-15 — Positive controls for secondary-pass visibility
Status: SCOPED; tags visibility, shadow, reflection, culling.

Evidence: Actual 2012 LOD1 completely outside primary camera: exclusion changed 271442 shadow pixels and 46533 pixels of a planar mirror, 73181 in reflected SubViewport. Both safe restore and repetition exact. ReflectionProbe no measured contribution (INCONCLUSIVE).

Limits: Controlled reflection camera and mirror, no general clip-plane, arbitrary light, rough reflection or production multipass certificate. ReflectionProbe result cannot be generalized.

Reuse: For every secondary pass demonstrate an excluded contributor with a positive control before accepting culling; retain conservative inclusion when uncertain.

## AGL-ABBA-16 — Tail-latency testing across load levels
Status: SCOPED; tags performance, benchmark, buffers.

Evidence: REV13 actual 2012 LOD1 five sizes, 80 receipts and 80 repeat PNG checks; 40-car articulated P95 compact 91.791 -> isolated indexed 84.4065 ms, both blocks favorable. 20-car static P95 59.8995 -> 88.4095 ms, 1-car regressions; 40 wheel medians block directions disagree.

Limits: 12-frame historical P95 is observed maximum; software wall cadence; direct RenderingServer API effect not isolated from renderer architecture. Full performance BLOCKED.

Reuse: Compare all grid sizes and modes with unchanged load, disclose per-block contradictions and sample size; require physical GPU and independent tests before policy selection.

## Replay and self-critique
Extract local REV13 ZIP; run python audit_rev13.py DATA_DIR using exact REV12 and original CI archives. Native commands and evidence sources in local README. Source independent CI: https://github.com/Jugadru/apex-asset-factory/actions/runs/48191249924. New scoped CI: https://github.com/Jugadru/apex-asset-factory/actions/runs/48365363291. Preserve the shared identity negative case and ReflectionProbe inconclusive result. Distinguish empirical secondary pass fixtures from production visibility. No new modeling, artistic fidelity, collision, physical GPU, or global latency certification. Prior AGL cards remain scoped to PR #17 and may be indexed via immutable source references.
