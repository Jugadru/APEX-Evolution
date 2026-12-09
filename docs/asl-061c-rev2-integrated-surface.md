# ASL 0.6.1-C REV2 — integrated surface research checkpoint (2026-12-09)

Memory retrieved before modeling at 00401fef27d6b5c992dab8b0675018e09d1a6dca (482 records); registry base ddabdd2e5eb1706c968266c65a50ed0b982017a2. Original synthetic assembly. REV1 ZIP SHA256 2e61ee93765002070e8b94c4c820d39226cc8923ba5b1fa6bce929a962f5437c, 111 manifest entries verified; nested C manifest 74 verified. 127 historical Python methods rerun, 13 new checks. Frozen 0.5 mm/8 degree final sampled limits unchanged. New design intentionally widens outer contour and aperture while preserving all eight CAD pieces. No weight change, merge or production.

## ASL-061CR2-CURVE — Periodic spline outline with protected mechanical rim
Status: SCOPED.
Evidence: Three outline representations: original polygon, 6 mm round offset of fixed housing rim and periodic cubic spline interpolating offset samples. Spline chosen, 277 chord segments, 0.0243273 mm max sampled chord error (gate .05), zero periodic 0/1/2 derivative residuals, positive sampled speed. 418.961 mm width, 5.85912 mm seat margin, 1.995465 mm projected aperture gap. Actual projected coverage and ray controls pass.
Limits: C2 parameter curve and valid sampled polygon do not prove continuous simplicity, optimal fairness or visually rounded identity. External aperture intentionally redesigned; mechanical rim preserved. Not arbitrary curve booleans.
Reuse: Separate functional rim from external styling, compare polygon/round/periodic alternatives, inspect actual chord and projected clearance, certify continuous trim separately.

## ASL-061CR2-SHARED — Coordinated exterior graph and protected seat partition
Status: SCOPED.
Evidence: Shared quintic exterior elevation plus prior compact crown; separate lens band, gasket seat, interior and three body chart strips. Reference height residual 8.88e-16 mm by construction, flat-body counterexample 1.68945 mm at aperture. Eight CAD parts each OBJ/NPZ/STEP byte-identical. Final lens uncovered seat 1.668e-8 mm², crown 7.999744 mm, valley 0; actual ray/projection and 28 CAD pairs pass.
Limits: Separated parts with gap, not a welded C2 seam. Vertical thickness 2.5/2 mm only; no actual sealing, general injectivity or optical performance. Reference residual not independent art evidence.
Reuse: Coordinate both surfaces in common graph where appropriate, preserve contact regions via conforming constraints, audit actual mesh boundaries and coverage; use other charts for overhangs.

## ASL-061CR2-DENSITY — Curved integration increases mesh cost and exposes angular tails
Status: NEGATIVE_CONTROL.
Evidence: 6/4/3 mm candidates fail on both new parts; body 3 mm old probes 7.435907 deg pass, new reserve 9.175802 deg FAIL. Final 2 mm lens/body 42496/45164 triangles; fresh 654112/673728 probes max angle 6.810151/6.280181 deg, chord .068211/.070220 mm. Assembly 96506 vs 25426 triangles (+279.56%). Exact stored self-contact 316585+374493 candidates, zero improper contacts.
Limits: Sampled, not continuous approximation bound. Uniform cell CDT, no adaptive optimization, same designed family; more geometry not artistic evidence.
Reuse: Preserve rejected coarse cases; measure angular tails with independent distributions and compare at same gates. Investigate conforming refinement and sliver prevention before production.

## ASL-061CR2-NATIVE — Native compression exception for curved boundary slivers
Status: SCOPED.
Evidence: Blender 5.3 RC 10/10 imports. Godot 4.7.2 default 8/10, lens 19 and panel 18 triangles area <=1e-12 m². Disable compression only for those two parts, unchanged OBJ; corrected 10/10, zero degenerates. Prior ASL-OPS-09 precision technique transfers to new fixture.
Limits: No production default-compression pass; RAM/VRAM and decoded exact contact/clearance not measured. Selective exception is not a universal recommendation.
Reuse: Audit imported buffers; retain standard failure, prefer mesh quality repair when default compression required; measure precision and performance independently.

## ASL-061CR2-ART — Integrated surface prototype still lacks convincing optical anatomy
Status: PRELIMINARY.
Evidence: 127 prior +13 new verification methods, five actual native Workbench diagnostics. Rounded spline and surrounding body roll produce physically separated sculpted skin; self-critique notes angular planform, rectangular panel, ridge-like reflections, jagged flat-normal zebra and opaque diagnostic lens.
Limits: Partial REV2-A only. No new projector or optical simulation, generic declarative assembly, full deterministic replay, independent human assessment or industrial calibration. No production, no 0.7.
Reuse: Redesign global shape and surface fairness before adding detail; compare fixed views and optical elements with separate function/appearance gates. Preserve DV26/DV29.

## Local evidence and reproduction
Archive APEX_Shape_Language_0.6.1-C_REV2_Integrated_Surface.zip, 34928468 bytes, 82 entries, 81 manifest hashes and CRC verified. SHA256 86847970e6ac1da9467ff11eaf981b9a70914802f9500e1560b101feb7ffcf41. No local geometry or binaries published. Source/evidence hashes:
- rev2.py 2b590f7bad557e89c590416dec96cac389ce7a81d018b29e1c75fb52ae9481a1
- verify_rev2.py 2890bb16038d775033614f3552332ab774244048641436d54896e4f802e93529
- results.json 36028f78ad260c95514b2115e2d7feaf9c0a0b572bda04c4241d03b2e426b481
- fresh_probes.json 1e5a29b896edb5fdea516d0ed54320cf23a04d923bfebb0cca4788bfdc27007b
- verify.log cd546e755599a3506f62d8d8a6c87a74365d60f82cdf020803b1dae4a353ce51
- exact.log c0e954ff3991bc6494e6dcc6b5dfa661fa51458c405d8c4624a45f9582bb54dc
- godot_default_fail.log 6fc415e55d75609ad54f29d580643128419546bd4f2d46bdb9c30cef120abd5a
- godot_precision_test.log 192a5239e3f1b8491b050641b6c454d5b1396828dddbc4cf88c4efd9bd2e8caa
Restore nested baseline using README; execute rev2.py, exact_rev2.py, run_native_rev2.sh (expected default failure), native_precision.sh, render_rev2.py and verify_rev2.py. First geometry driver exceeded call time after lens and body coarse grids; resumed from stored report, full replay not tested. 6 mm lens degeneracy and coarse angular failures retained. Exact audit limited to new stored binary64 meshes; no continuous, native-decoded or combined assembly exact proof. Default compression failure unresolved under default setting, not a tolerance relaxation. No general DSL, optics, DV26/DV29 or full 0.6.1/0.7 approval. References: SciPy CubicSpline periodic boundary condition and Shapely buffer round join API documentation.
