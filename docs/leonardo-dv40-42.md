# Leonardo DV40–42 — chart retopology, isolated defect detection and repair
2026-12-09. Research only. Recovered 412 artist records at 4f5412f9f8dc470693ee0a6ab2bed63b8ce4a3fe. DV38 general production remains blocked, DV26 industrial and DV29 independent art remain open. No vehicle, asset publication, weight change, merge or promotion.

## DV40 — four-corner disk chart retopology
Three original synthetic triangulated disks: 45x33 samples, jitter ±.27 source grid intervals internally, 2816 triangles each, shuffled vertices and faces. Algorithm receives XYZ, triangle connectivity and four ordered semantic corners; no source UV. Extract single boundary, map four arcs to square by normalized arc length, solve uniform graph Laplacian with positive weights for interior UV, inverse-map regular 33x25 queries through source UV triangles by barycentric interpolation. 768 editable quads (1536 triangles) per output, 45.45% fewer triangles. Independent analytic evaluation: 500 random points per shape (seed 40420), exhaustive closest-triangle distances and normal angle versus analytic finite-difference normal. Frozen criteria RMS <=2 mm, max <=8 mm, normal P95 <=8 degrees, area >1e-12 m², positive UV orientation and fixed corners. 
| Family | RMS mm | Max mm | P95 normal deg | min UV determinant |
|---|---:|---:|---:|---:|
| rolled | .477065 | .878076 | 3.239537 | .000668961 |
| saddle | .180395 | .532107 | 2.163619 | .000671624 |
| twist | .145782 | .479065 | 2.357876 | .000661724 |
3/3 numeric gates. Each output Euler 1, 112 boundary edges, edge incidence <=2, all vertices used. Corner discrepancy <3e-16 mm. Rolled fixture has same XY with Z difference 534.2153765 mm; global height representation insufficient. Limits: known semantic corners, disk topology only; no arbitrary holes/closed surfaces, automatic chart segmentation or anatomy-guided retopology. Sampled one-direction error, not symmetric Hausdorff. Edge flow slightly wavy in visual check, no global intersections or professional artistic approval.

## DV41 — isolated spike detection without damage mask
Three smooth synthetic height charts, shuffled 45x35 points, 12 isolated ±8 mm corruptions per chart, separation >55 mm and away from boundaries. Local quadratic prediction on 32 XY neighbors excluding center; six IRLS rounds with MAD scale and Huber-style weighting; flag residual >2 mm. Frozen precision >=95%, recall >=90%; clean and protected intentional crease controls. 36 TP, 0 FP, 0 FN in damaged cases; controls zero flags. Known semantic crease protected within 60 mm of x=0 (245 points); no claim of detecting faults within protection. Two counterexamples: unprotected intentional crease 35 false flags; broad smooth bump peak 7.875587 mm, 53 vertices >2 mm displacement, zero detected, max residual .230148 mm. Do not treat local residual as a universal artistic critic; use reference/intent and multiscale methods, abstain on ambiguous features.

## DV42 — predicted-mask repair with feedback
Exclude flagged neighbors, refit local quadratic at flagged locations, replace only their heights, reevaluate detector. No true damage mask used in repair. RMS before .698297 mm on each damaged chart; after .000297314/.000392232/.000164680 mm; maximum error .008468035/.007902194/.002364058 mm. Reductions 99.9574/99.9438/99.9764%; zero outside change and zero post-repair flags. All five cases pass frozen reduction >=85%, max <=2 mm, outside change <=1e-6 mm, no new flags. Scope: sparse isolated synthetic height-chart corruption, not arbitrary 3D repair or intended form inference. No DV38 global clearance proof.

## Execution and local archive
10/10 new tests, ten prior archives CRC checked and 85/85 prior artifact verification tests rerun (not full regeneration). Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, Trimesh 4.11.1. Blender 5.3 RC f78a5e153839, Godot 4.7.2 ed1daf0bf: 13/13 GLB imports each, 34000 triangles, zero area degenerates at threshold 1e-12 m² in Blender and Trimesh readback. Three native editable quad meshes, 2304 total quads; two Workbench renders. EGL warnings did not prevent output. Godot import counts only; no GPU or performance claim. E0/full Evolution code suite NOT_RUN. No external code copied. 
Local APEX_Leonardo_40_42.zip: 43 entries, 2896354 bytes, SHA256 9e7227dc813a67749c153ef51dc5231a70a66ced0611edcb8e6534c56ab1b3c8; CRC and 42 manifest hashes checked. Not hosted in public repository. Commands: sha256sum -c protocol.sha256; OPENBLAS_NUM_THREADS=1 python experiment.py; python stress.py; blender -b -t 4 --python-exit-code 1 --python native.py; godot --headless --path . --script verify_godot.gd; python -m unittest -v test_leonardo. regressions.py expects prior archives in /mnt/data.
| File | SHA256 |
|---|---|
| protocol.json | 26466ad8bdcb21d5b3d82d72a6b12670bc5e0c3899b107d4a7fe523a3fede5aa |
| experiment.py | f4511ca23e1c1ffca9c2e4aff685840f7330bf3f8f3d57f15bbeb23d96ec6af1 |
| stress.py | 1dd4e9b80c3cdddd28417acc66b205e38fd09517874bef861a0b5d44240d4640 |
| results.json | a454502cb392990781a1287371426f8ff7a339a2cadc9d1ce6ecaf7d192c0f33 |
| stress.json | bb3712d80dc89d34d3b879aaebcaccc1492303a2276fe84ddbf299d7f7a7b724 |
| native.py | b495aa2f490b64c0f60e2f001e460fcdf73050f668c4fbcb5f2d1e26216677a5 |
| tests.log | 53407c2423a99ff356c2e36805ccec3b5bf216a55bfd010f0c3fa31c73d59337 |
| regressions.json | ef7eab92b209359fdbaa993c12c9d41750468dd472f4bdd1143a0610e359da7b |
| blender_import.json | 0e98a5289ece2b8eb1e63f2bb8c6a308db0b1981f793f181beb556877839da8d |
| godot_import.json | 3121249267558b8770f5dc2ec29b974c9fb2fbd16dc7b5e4f2e83d5bedcbfc32 |

All cases are now exposed regression fixtures, never future blind holdouts. References: https://doc.cgal.org/latest/Surface_mesh_parameterization/index.html ; https://doi.org/10.1145/1073204.1073227 (related robust fitting, not code copied). Next: feature and chart segmentation, bidirectional geometry error, intentional feature inference and broad-defect detection, collision-constrained repair, DV43–45. Keep all prior gates and negative controls. No full industrial or artistic homologation.
