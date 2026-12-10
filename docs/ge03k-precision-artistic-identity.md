# GE03K — Precision & Artistic Identity: operational evidence
2026-12-10. Experimental local archive APEX_Geometric_Evolution_Lab_GE03K_0.3K.zip, SHA256 28fa53a325f4689ba948b0765eb50810de5650ad7f8998f76ad9dfb9f6664edf, 165191787 bytes, 117 ZIP entries, 116/116 manifest and CRC verified. Not hosted here. 2215 historic manifest entries, 177+15 Python and 188+9 Blender checks PASS, 487439 new native triangles and six valid CPU Cycles renders (initial obstructed render retained). 4000 fresh native BMW rays. Memory retrieved 538df3e5b2220321fa2b2f164997eef114ff86f1. GE-OPS-51–56 reconciled verbatim at ee0b8e3e225686ac59725caa1dbce6750e857f11, verified at 1418153dc60ac4a99da29be87b4c32461580f1af. History reruns not regeneration of all searches/renders; initial replay argument and temporary metadata errors preserved and corrected without gate change. Python 3.13.5, OCP 7.9.3.1, Blender 5.3 RC f78a5e153839. No private assets or derivative data/images published, no weights changed.

### GE-OPS-57 — Constrained incremental BMW character correction
- Status: SCOPED
- Evidence: GE03K: three 36-declared-DOF candidates x18 options, all fail 10% position guard; 7-mode Gaussian tess FAIL .001149284. Freeze global 36, add 2 amplitudes and 4 inherited line params; Gaussian vs compact 18 starts each, hard train +5% guard. 2x1000 fresh native rays: Gaussian position .001072458/.000941264 vs global .001147000/.000980793; reflection .189226617/.181356987 vs .253532024/.208529148; sampled tess .000212403, 73728 tris. Compact passes position but second reflection worsens.
- Scope/counterexample: Not equal total complexity vs prior independent 36-DOF reconstruction; fixed baseline plus inherited shape prior. Gaussian noncompact; compact transverse two-jets exact but not longitudinal boundary protected. Normal P95 worsens, far-end highlight weak and broader reflection differs; same digital chart, no independent art.
- Reuse: Use constrained incremental correction rather than discard good global fit. Count inherited coefficients separately, freeze before fresh reserves; retain position/tess and normal-tail negatives. bmw_k.py, incremental_k.py.

### GE-OPS-58 — Quadratic background and semantic graph counterexamples
- Status: SCOPED
- Evidence: GE03K: same 1089 heights, replace J robust bilinear background with quadratic terms. Historic curved precision .497925/.540909→1/1; weak and two new curved pairs pass. Skeleton suppress diagonal shortcuts and prune terminal spurs <=.065; old fork 7→3 ends and 1 branch, coverage1, precision .878453 FAIL; rotated fork 3 ends/3 branches, precision .924324 FAIL.
- Scope/counterexample: Related analytic quadratic backgrounds; precision not full coverage of pair lines. Both fork cases remain rejected, not arbitrary graph topology or intention recognition.
- Reuse: Compare backgrounds supported by observations; retain separate precision, coverage, branch and endpoint gates; never claim semantic topology from raw pixel skeleton. semantic_k.py.

### GE-OPS-59 — Classical two-level THB truncation and equal active controls
- Status: SCOPED
- Evidence: GE03K nested cubic knot insertion, deactivate supported coarse functions, truncate active fine rows. 67 HB/THB equal rank and RMSE, THB unity error4.44e-16 vs HB .81048. 60-DOF HB/THB/global on four fixtures, 1024 train/4096 reserve; THB unity3.33e-16 vs HB .666667; condition49.59 vs HB64.73/global28.20; THB lower RMSE 3/4, ridge FAIL comparison .002903 vs .002763.
- Scope/counterexample: Numerical basis audit on two-level aligned rectangular domains, not complete multilevel adaptive THB or native CAD conversion. Same span HB/THB, equal fit expected; global better conditioning.
- Reuse: Use actual knot insertion and support-contained truncation; compare equal active rank and observation budget, preserve uniform ridge winner. thb67_k.py, thb_k.py.

### GE-OPS-60 — Equal-budget leverage acquisition and peak/RMSE tradeoff
- Status: NEGATIVE_CONTROL
- Evidence: GE03K: 4 profiles x2 schedules, 256 common +256 new, same 60 THB controls, 4096 reserved. Adaptive max error improves 3/4, RMSE only1/4; hidden compact detail max .005867 vs uniform .005823 worsens.
- Scope/counterexample: Leverage and residual score are heuristic, not calibrated uncertainty; known synthetic graph, fixed strip after first queries. Hidden detail ambiguity remains. No canonical guided subdivision.
- Reuse: Count actual queries, compare both maximum and RMSE, preserve hidden-detail negative and prior exact invisible-bump witness. acquisition_k.py.

### GE-OPS-61 — Conforming local continuous tessellation of historical singular octagon
- Status: SCOPED
- Evidence: GE03K: historical H ideal graph, J corner blow-up r^3 per 64x64 grid, centered weighted quotient jets, exact dyadic lattice 2^100. First uncached 99927 tris/1780 unresolved. Cached unchanged faces, shared longest-edge splits: 102415 triangles/51857 verts, zero unresolved; ideal bound .0009898811135788518, outward vertex+float32 L1 .0000000338735232433, combined .0009899149871020953 <=.001. Exact area/positive orientation/Euler1/zero stray/nonmanifold, native exact float32 and face readback, native min area4.718942e-9 >=1e-9. 5000 sampled max5.45137e-5.
- Scope/counterexample: Scoped to ideal historical chart, binary64 stored vertices/coeffs with normalized distances rederived, IEEE outward assumptions. No independent formal verification, general curvature/normal/collision or arbitrary SSI proof. Corrected render shows irregular reflections. Initial scene cube occlusion retained.
- Reuse: Use per-corner radial/angular enclosures, centered quotient derivative recurrences, cache unchanged indexed faces, exact dyadic shared midpoints, verify actual decoded vertices and topology. Do not use favorable sampled error or certificate as art approval. singular_k.py, vertex_k.py, native_singular_k.py.

### GE-OPS-62 — Cubic critical sections and exact independent affine contact
- Status: SCOPED
- Evidence: GE03K: extend critical sections to degree3 in v, three cubic controls pass, historical irrational event INCONCLUSIVE. Native OCCT 2/1 lines for two controls. Exact rational rank3 independent affine patches clipped in four parameters: segment (1/2,0,0)→(1/2,3/4,0), point (1,1,0), two separations. Native 1/0/0/0 curves; coplanar INCONCLUSIVE.
- Scope/counterexample: Cubic sections still common XY chart, no general component gluing or irrational sections. Independent affine only, not arbitrary nonlinear SSI. Native zero curves misses point.
- Reuse: Use exact discriminant events and slab counts; for independent affine charts solve rational linear equations and clip all four parameters; keep coplanar and nonlinear blockers. contact_k.py.

## Recovery
Use authorized original archive and verify SHA256/manifest, read README and protocol. restore_k.py, env.sh, historical_regress.sh before historical_native.sh in isolated copies. BMW fit freeze 084814e06424e0d62216e86a5ebb11140971150841635b9819b5d7b96a02ff46; incremental freeze e4999a405cf15fa6d337cbc598b2a8912669eb7c756446bfba17bc7614c5f772, native fresh reference scripts. Run semantic_k.py, thb67_k.py, thb_k.py, acquisition_k.py, contact_k.py, singular_initial_k.py in separate output, singular_k.py, vertex_k.py, native_bmw_k.py, native_singular_k.py, test_ge03k.py. Gates unchanged G0 1e-6, G1 .05deg, G2 .005, tess .001, max150000 tris, min area1e-9, reserve RMSE .055/max .14/mean normal16deg, drift .01 and position guard +10%. No new evolutionary runs or canonical guided subdivision. Semantic fork, general nonlinear SSI, independent art, DV26/DV29, Class-A and generalization open; GE04/full vehicle/production blocked. No merge or weight training.
