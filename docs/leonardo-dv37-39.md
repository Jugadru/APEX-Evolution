# Leonardo DV37–39 — constrained 3D editing, plane contact and detail transport
Date 2026-12-09. Research only. Recovered PR #4 at 9cb3d426255b8f376be4c5c10c8b1c8f9468df60 (247 catalog records). DV36 heat FEM remains prior scoped evidence, not rerun. DV26 industrial and DV29 independent art remain open. No full car, production approval, weight change, asset publication or merge.

## Evidence
Seven previous archives CRC checked and verify.py rerun from isolated extractions: 53/53 (5+6+8+9+10+7+8). This verifies existing artifacts/reports, not full regeneration. Python 3.13.5 / NumPy 2.3.5 / SciPy 1.17.0 / Trimesh 4.11.1, Blender 5.3 RC f78a5e153839 (all six supplied parts matched SHA checksums), Godot 4.7.2 ed1daf0bf. Frozen protocol before execution. 8/8 new verification tests, 24/24 GLBs imported in each native engine, 48,762 triangles, zero area <=1e-12 m². Blender nonadjacent BVH screen 0 pairs on 18 accepted/original meshes; positive controls 56/40/56. Shared-vertex pairs excluded; not a general intersection certificate. Three native Workbench renders. EGL/Vulkan warnings did not prevent rendering. No GPU benchmark.

## DV37 — anchored vector ARAP (SCOPED)
Uniform edge weights, local proper SVD rotations, global sparse Laplacian solve with hard constraints. Initial vector displacement minimizes norm squared of combinatorial Laplacian. Identical 31x15 triangulated warped grids, two columns at each end fixed, right targets from cylindrical bends of 45°,65°,-35°, left original. 160 local/global iterations. Frozen criteria: anchor error <=1e-8 m, RMS relative edge-length strain <=.08, maximum absolute strain <=.30, area >1e-12 m², ARAP RMS no worse than baseline, relative energy increase <=1e-8.
| Fixture | Baseline RMS strain (%) | ARAP RMS strain (%) |
|---|---:|---:|
| 45° | 1.410902 | .244615 |
| 65° | 2.895803 | .453342 |
| -35° | 1.014562 | .152561 |
Both methods 3/3 pass. Worst max strain 17.265656% baseline vs 1.908257% ARAP. Zero anchor error, observed nonincreasing ARAP energy. No claim of global optimum, general shape fidelity, arbitrary irregular triangulation or collision robustness. Edge preservation is not artistic approval. Use source controls and fresh fixtures.

## DV38-PLANE — trajectory bound against fixed plane (SCOPED, DV38 general gate OPEN)
For signed vertex distance g to fixed plane and signed displacement v, compute alpha=min(1,min((g-.00301)/(-v)) over v<0). Given initially safe vertices and linear trajectory, every vertex and barycentric point of each fixed-connectivity triangle stays at least 3.01 mm above plane for accepted fraction. Three curved panel fixtures with obstacle plane horizontal or tilted 27°/-41°. Full requests rejected: min full gaps -24/-18/-27 mm. Separate partial candidates alpha .4598/.5798/.3998 (not accepted as full hard request). Blender detects 56/40/56 nonadjacent overlaps in full controls, zero in limited candidates. Native BVH is endpoint-only. Analytic bound assumes fixed plane, linear vertex paths; no arbitrary self-contact, moving obstacle, thickness, containment, curved contact or nonlinear trajectories. DV38 full self-intersection remains open. Do not silently weaken handle constraints; ask for or explicitly label partial edit.

## DV39 — registered local-frame residual transport (SCOPED)
Coarse planar registered grid 61x39; three-component detail residual, rigid 60° rotation, cylindrical bend 75°, twist 50°. Estimate orthonormal tangent/normal frames from second-order finite differences; transport known local coefficients. Analytic reference frames as oracle. Frozen RMS <=0.1 mm, max <=0.3 mm, length error <=1e-9 m, area >1e-12 m². Fixed world residual 0/3; local 3/3. World RMS 1.837503/1.329549/.829024 mm; max 3.189941/3.716138/2.537969 mm. Local worst RMS .0000082594 mm, max .0000234214 mm, length error <1e-15 mm. Registration and analytic target known by construction; no remeshing, inferred correspondence, arbitrary strain or physical material/texture preservation. Length preservation alone misses orientation error. Test detail transfer on irregular, independently registered geometry next.

## Reproducible local archive
APEX_Leonardo_37_39.zip: SHA256 d7e409685cf74582103675259187c22a4494ef6783248763276c98405de7fe14; 45 entries; CRC and per-file manifest verified. Archive is delivered locally, not published here. Source and rejected candidates retained.
Commands: sha256sum -c protocol.sha256; OPENBLAS_NUM_THREADS=1 python experiment.py; blender -b -t 4 --python-exit-code 1 --python native.py; godot --headless --path . --script verify_godot.gd; python -m unittest -v.
| File | SHA256 |
|---|---|
| protocol.json | 1283d08d78363763b52e2e250109a014b213df0ef604b3308d793a8c6589d74e |
| experiment.py | c425697cf11f24ff2be322761705a2eec2c3568e191e312e5a0b32e8fb61fb8c |
| results.json | 89208367f5116710769833fd5347c3ec12ac669b6f51619f965c8e3f6802b46b |
| native.py | 41e3b745b3ff77dbd2c32b9acb8351a1c1cfb6c20ca4f8b7460087bd8f7402a3 |
| blender_import.json | 6b7e0ae5a185ed785963c8a8833627aea4ca2133a7de045d4b750fec4698d92e |
| godot_import.json | a8e1d74df6dbb88a82c5c245472774843edd23ac0184d1ae8aefac2bc3cda488 |
| tests.log | f7f17cea9f84c5355bcfe76ddd056f98ce52c30196eeb83b341321800a374e57 |
| regressions.log | 2b8d4c7fe001365c09588d5ade6cd9f520540604e8bc8be8955e581fcc04955c |

## Next gates / nonclaims
DV36 comparative rerun, full DV38, DV40–45, DV26 calibrated physical reference, DV29 independent artistic assessment, UV2/LOD/PBR, full historical regeneration and GPU performance NOT_RUN. Separate Evolution E0/full suite NOT_RUN (documentation branch, not source branch). Need continuous collision detection for general triangle pairs, self-contact including adjacent/degenerate cases, vector edits with collision constraints and retained details, retopology from unknown shapes, independent defect detection. Existing cases are exposed regressions, not blind future holdouts. No automatic merge.
References: https://doi.org/10.2312/SGP/SGP07/109-116 ; https://diglib.eg.org/items/ee43c2c6-4956-4ff0-9db1-c946306a5b99 ; https://docs.blender.org/api/current/mathutils.bvhtree.html ; https://doi.org/10.1145/3450626.3459767 (IPC not implemented). No external code copied.
