# ASL 0.6.1-A — Adaptive Trimming: scoped operational evidence

2026-12-09. Recovery from PR #4 at 90bf72bb00876bd3ddeeb813514630eb2de56fc4. Registry base 151af00f6429e5ca1fb9680d4700ffc6f848542a. DV07, DV05/DV10, ASL-OPS-08/09/11 and GE-OPS-10 recovered before modeling. Original ASL 0.6 source and checkpoint preserved; no release or production changes. Two synthetic curved panels, not industrial art.

## Protocol and results
Original ZIP SHA256 e646d7f97e8ef6932ac86ace38e9bd2721b7ba82e51d5609f84533574751d62c; 174/174 manifest entries checked. 78 distinct prior Python methods rerun; incorrect initial unittest path failed, corrected working-directory execution passed. 9/9 new Python tests incl. deterministic replay, document operator, UV boundary/coverage, rejection controls, hole rays. 4/4 native Blender/Godot imports, zero triangles area <=1e-12 m², default Godot compression. Final source-generated OBJ hashes match native-imported files. Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, Shapely 2.1.2; Blender 5.3 RC f78a5e153839 / Godot 4.7.2 ed1daf0bf. Frozen final gates: <50960 triangles each, <=100000 overall per model, same old 0.5 mm surface/wall and 8 degree limits, offset margin <.8, Jacobian >1e-8, paired thickness error <=1e-12 m, UV coverage/overlap <1e-12, topology, orientation and ray gates. Final 12 barycentric probes per face include shared centroid and 11 different samples; not all withheld. Boundary polygon approximates original ellipse, not exact continuous domain. New code uses fixed boundary samples, unconstrained Delaunay with explicit edge audit, midpoints of failing interior edges, and union/overlap audit. No general CDT claim.

## ASL-061A-TRIM — Audited Delaunay adaptive trimming
Status: SCOPED.

Evidence: ASL 0.6.1-A: two original curved single-patch elliptical shells, 50960 triangles each to 6028/6216; sampled position 0.392524/0.378921 mm, normal 3.51917/4.00764 degrees, walls 0.306008/0.277501 mm. All prior 0.5 mm/8 degree gates, ray tests, UV polygon coverage and 2 mm paired offset passed; 78/78 prior + 9/9 new Python tests; 4/4 native OBJ imports. Deterministic geometry and final OBJ hash identity.

Limits: Unconstrained Delaunay with explicit boundary/coverage audit, not general constrained triangulation; single interior ellipse per regular patch, same exposed fixtures, global UV retriangulation; no exact curved-domain or global error/clearance proof.

Reuse: Preserve boundary vertex IDs, seed adequately, refine failing interior edges, independently audit required edges, union/overlap and exact analytic wall probes. Reject missing constraints; test non-star/multi-patch separately.

## ASL-061A-SEED-FAIL — Sparse seeds and indiscriminate refinement failure
Status: NEGATIVE_CONTROL.

Evidence: ASL 0.6.1-A initial boundary 128 ellipse/48 per side, 13-grid seeds and centroid+edge insertion: both adaptive candidates hit iteration budget. Improved 192/64, 33-grid and edge-only insertion converged in 2 refinement rounds on both fixtures; coarse candidate still fails position gate.

Limits: Multiple factors changed together; no attribution to one factor. Refinement targets 0.3 mm/5.5 degrees to 0.4 mm/7 degrees, still stricter than unchanged final 0.5 mm/8 degrees.

Reuse: Retain failed candidates and log iteration/budget; treat initial seed distribution, boundary sampling and insertion policy as experimental variables, not universal constants.

## ASL-061A-SAFETY — Opposing shell distance and nonincident BVH screen
Status: SCOPED.

Evidence: Blender 5.3 RC float BVH crossing/distant controls pass, zero reported overlaps for faces sharing no vertex on both final meshes; 8146/8428 vertex+centroid probes in both directions give nearest opposite-sheet minima 1.995920/1.993792 mm despite exact 2 mm corresponding offset.

Limits: Not exact self-intersection or global minimum thickness proof; excludes shared-index faces, coplanar/other contacts may escape; samples stored float triangle meshes, not analytic limit. No new minimum thickness gate or independent art review.

Reuse: Use positive and negative controls; distinguish paired offset from actual nearest opposing surfaces; follow with rigorous intersection, containment and thickness certification where required.

## Local evidence
APEX_Shape_Language_0.6.1-A_Adaptive_Trimming.zip: 49 entries, 48 manifest hashes and CRC passed. SHA256 21e4d64eb362e1e65ceb1c0c83bf72ef79638131a95e73c12124db58c3c235eb.
- adaptive061.py aaf44cac2c0f3a63ff4be01fef4665e68c4a34959707ae9dc13367b1e1198bbd
- results.json 8a0da7eb3d7218f4e711a452bbf2bdd7cb89ac6ecb5f96889b42100bd6d90a0d
- test061_final.log 40344c269dc564bf42e33d730a2d09c4013d338cecd49d0c002ec7b6ea178cf7
- safety.json b80a13a3e37c82b44be77b62eac5ac211bf41722ad1dffbc4efa38c2325743c7

Reproduce from local package README: restore exact baseline, run adaptive061.py, verify061.py, regression commands, run_native.sh and safety061.py. No binaries, mesh files or private source published. Future ASL 0.6.1-B/C: arbitrary/multipatch trims, certified geometry safety, functional headlight assembly. No ASL 0.7 promotion. DV26/DV29 remain open. No weight training.
