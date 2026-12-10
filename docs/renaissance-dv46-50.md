# Renaissance DV46–50 — observed geometry, routing and multiscale review
2026-12-10. Research only. Recovered 499 records at 5d57cb551cbf19f4dd4fed2f612c590edf17602b. No production, merge, full car, model-weight update or private asset publication. DV26/DV29 and general DV38 remain open.

## Scoped results
- DV46/47: original synthetic triangulations, fixed 25-degree dihedral threshold, boundary cycles, Euler characteristic, edge incidence/orientation and vertex-link connectivity. Five geometry fixtures plus invalid vertex-link control: 6/6 topology outcomes; five rigid rotation/translation invariance checks, shuffled vertex and face indices. Single crease 24 true positive edges, crossed crease 54, zero false positives/negatives in initial fixtures. Smooth panel 1 patch, single crease 2, crossed crease 4, annulus 1, sphere 1. Geometric segmentation is not semantic anatomy. No global intersection or comprehensive input-validity certificate. Negative control: 18.18055-degree crease missed all 16 edges at each of 21/41/81 longitudinal resolutions. Preserve threshold and counterexample.
- DV48: rule router uses observed topology and patch count, supplied intent/corner/trim declarations. Seven expected decisions, four abstentions. Routes recommend or refuse; downstream operators not executed in this test. Not autonomous intent or optimal selection.
- DV49: identical bump geometry may be intentional or a defect. Unknown intent REVIEW, declared feature PRESERVE, declared smooth target INSPECT. Explicit policy, not learned intent inference; no automatic edit.
- DV50: robust leave-one-out local quadratic (32 neighbors, 6 IRLS rounds) plus global robust quadratic (12 rounds), flags when either absolute residual exceeds 2 mm. Seed 4650, five related synthetic 49x41 height charts; known quadratic baseline for fixtures but truth not supplied to detector. Oracle core displacement >3 mm, background <1 mm, ambiguous band excluded. Frozen core recall >=.90 and background FP <=.01. Broad cases local 0/84 and 0/171 vs combined 84/84 and 171/171. Mixed 8/92 vs 92/92; spikes 8/8 both. Zero background false positives on these fixtures; clean zero flags. All five scoped gates pass. Adversarial intentional organic sinusoidal shape: 1414/2009 vertices flagged by combined, zero by local, max coarse residual 10.3504 mm. Do not treat quadratic prior as universal. No automatic repair, real scan, or autonomous artistic critic. All exposed cases are now regression fixtures, not blind holdouts.

## Execution
12 archives CRC checked, 105/105 prior artifact verifier tests rerun (not regeneration), 8/8 new checks. Blender 5.3 RC f78a5e153839 (six binary parts SHA verified), Godot 4.7.2 ed1daf0bf, 10/10 GLBs imported each, 26040 triangles, zero degenerates at 1e-12 m² in Blender and Trimesh readback. One Workbench render, six original meshes colored by diagnostic labels, inspected framing. EGL warning did not prevent output. Godot import only, no FPS. E0/full Evolution source branch suite NOT_RUN. No global CCD, UV2, LOD, PBR or independent artistic approval.

## Reproduction
Local archive APEX_Renaissance_46_50.zip, 45 entries, 1393999 bytes, SHA256 5fffa400a5e1430964ab31d2d13fae26ff40ec0143ff233fc1ca2eb2485bf924; CRC and manifest checked. Archive not hosted publicly. Commands: sha256sum -c protocol.sha256; OPENBLAS_NUM_THREADS=1 python experiment.py; python stress.py; blender -b -t 4 --python-exit-code 1 --python native.py; godot --headless --path . --script verify_godot.gd; python -m unittest -v test_renaissance; python regressions.py (prior local archives required).
| File | SHA256 |
|---|---|
| renaissance.py | f1e7d9d153d8ed56f68085b53a0584791b268e7962f6134ecca352014ddf0ba6 |
| experiment.py | 603a9df4fb66815a8e4841e8a9bc1798c762b3ce427cec14301dc56de0805d48 |
| stress.py | 062593a64df84eb15cd7003c2ad52564ef3994f3243b81d8c147d10cf0473147 |
| protocol.json | 51ee26d5c843691c903fbc28c1b1410592466620607419b3c985062e2598a070 |
| results.json | 7b1680a34b0b3a9815020ea8f664d186be28f9794ae33040483f9bee385a1255 |
| stress.json | f6ebebe5c18df0819bd1743f5c345654fd6e15099f26d934059de0fa568f722f |
| tests.log | 37456a8917ffc28e985beb38d38601824a512118da3577db90ebd9dc31da9bd0 |
| regressions.json | f4db1b8cab80bcba314f6ec18acd8caa750421b248210de2abde7a917f2a0e0b |
| blender_import.json | 29d61c49404eb3cfc65f8ab1624142af79565d8ea62966d5d16893a369567042 |
| godot_import.json | 2110bebad758c3c6795129f8cc8c44605ebe819ef4d8c3a37b55cdfbd034ab14 |

Sources: https://doc.cgal.org/6.1.2/Polygon_mesh_processing/index.html ; https://www.sciencedirect.com/science/article/pii/S0031320314004312 . Original synthetic implementation, no external code copied.
Next DV51 feature-aligned retopology, DV52 calibrated reference, DV53 independent visual feedback; DV54/55 remain pending. Preserve negative controls and open gates. No automatic production promotion.
