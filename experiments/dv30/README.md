# DV30-U-REPL — Intrinsic locality on a folded developable panel (confirmed, restricted scope)

2026-12-09. Parent artistic memory c00555035d5f0c27626c09901396e79cadd8756c (PR #4). DV24 and DV11 motivated this exercise before concurrent updates were seen; the latter is not evidence for a general geodesic solver. No model weights changed. Public synthetic fixture only.

## Hypothesis and gates
A Euclidean compact brush can leak across nearby layers, even in XYZ. On a developable U-shaped panel parametrized by arclength s and transverse coordinate y, the intrinsic metric is exactly ds²+dy². Use d=hypot(s-cx,y-cy), q=d/0.23, w=max(1-q,0)^4*(4q+1); move by 0.035*w along the normal. Compare XY compact, XYZ compact, intrinsic Gaussian exp(-4q²), intrinsic compact on identical meshes. Three fixed cases (bend radii 0.03,0.07,0.15 m), two resolutions 51 and 101, 24 evaluations. No random seed. DV24 gates preserved: peak 35 ±0.05 mm, outside support <=0.001 mm, sampled normal dot >=0.8. Additional protected opposite-sheet displacement <=0.001 mm, consistent winding, connected mesh and triangle area >1e-12 m². All set before execution. Staggered samples for normal check; not a blind external reference.

## Results
| Method | Pass | Maximum opposite-sheet motion (mm) | Maximum outside intrinsic support (mm) | Minimum sampled normal dot |
|---|---:|---:|---:|---:|
| XY compact | 0/6 | 35 | 35 | 0.95214971 |
| XYZ compact | 2/6 | 21.34629012 | 21.34629012 | 0.95214971 |
| Intrinsic Gaussian | 0/6 | 8.86444e-11 | 0.64104736 | 0.96757264 |
| Intrinsic compact | 6/6 | 0 | 0 | 0.95214971 |

Python execution exit 0; 2.252 s measured internally (includes mesh audits and export). Four expected-outcome assertions executed. Blender 5.3.0 RC f78a5e153839: 4/4 OBJ imports, each 7701 vertices/15000 triangles; matching coordinates at native float precision, nondegenerate and equal face counts. Import success also holds for geometrically rejected methods: it is not a quality gate. No renders, Godot, collision, global thickness, G2 across the existing bend seams, or human aesthetic evaluation performed. Existing surface has straight-to-circular curvature discontinuities, outside the intended compact brush support. This is not a general mesh-geodesic implementation or a test of arbitrary topology.

## Reproduction
Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, Trimesh 4.11.1.
Run from repository root (fresh output, do not overwrite past evidence):
    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python experiments/dv30/dv30.py out/dv30
    blender -b -t 2 --python-exit-code 1 --python experiments/dv30/native.py -- "$PWD/out/dv30"

Source blobs match locally executed files: dv30.py e81b5fc9a0b9e7ab93690c06f6fd62611a7c65bc; native.py 724c303f240be03db1991188558ea4c659276d9a.
Local results.json SHA256 7219ff7663153f80d85b1fd40532461d541a8952c0a27a0b88dcc4c172e7b82a (includes timings); blender.json SHA256 91e6181b50522a331b05421cf70c55bf908d2b2415091883fed7306e3a838839. Raw meshes and logs remain in local checkpoint, not public repository.

## Reuse and counterexample
For layered developable panels with known metric, use intrinsic compact support and protect opposite sheets. XYZ may suffice when separation exceeds support (case 3 passes); do not prohibit XYZ universally. For nondevelopable surfaces, test geodesic approximation accuracy, cut loci, connectivity, mesh-density bias and collision separately. A smooth deformation field alone does not prove surface quality. All exposed cases are future regressions, not blind holdouts. DV26 and DV29 remain NOT_RUN. GE-04 and vehicle production not advanced. Historical suites not reexecuted in this isolated experiment; no historical files replaced or claims of homologation.

## Concurrent updates reviewed
PR #4 advanced to 7bc2479e3f2eaefd22b3fc52eeeaa52dbdaa435f and already contains numbered DV30–35, DV30-DIR and DV28-XYZ-T01. PRs #5 (DV24-L1), #6 (DV30-RES) and #7 (DV24-T01) contain closely related tests, including graph anisotropy and field-error failures. Treat this card as a complementary replication, not a new numbered phase or an independent blind discovery. Its distinguishing comparison is the intrinsic Gaussian control and the third gap where XYZ passes. It does not supersede the stricter pointwise field-error gates in #5/#7, which were not executed here. To avoid conflicting with parallel updates, this PR leaves the shared root memory index unchanged; the card is standalone in experiments/dv30/README.md. Integrate the index only after branch reconciliation and review.
