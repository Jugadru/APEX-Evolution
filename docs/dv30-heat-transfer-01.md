# DV36 / DV30-HEAT-T01 — intrinsic brush transfer

2026-12-09. Synthetic research only. Source skills DV30–35, DV30-DIR, DV28-XYZ-T01 and DV30-CHART reviewed; first experiment started from 8eea9f3af7306ff619b9541b27a6576df808ab1e, later updates read at f7ecd94200983e70c4cd21304641181f23d87684 before recording. This is a scoped complementary experiment, not a replacement for earlier gates or GE07 release. No weight changes, no assets published.

## Frozen protocol
Two developable open surfaces with an independent continuous-chart metric. Open cylinder R=.12 m, s from 0 to R*(2pi-.2), P=(R*cos(s/R),R*sin(s/R),t). Hairpin straight legs .31 m, bend radius .025 m; arc-length s from 0 to 2*.31+pi*.025; x=s on first leg, .31+R*sin(a) on bend, 2*.31+pi*R-s on return, y=R*(1-cos(a)), a=clip((s-.31)/R,0,pi), z=t. Both t in [-.16,.16] m. Source at s=0,t=0 (boundary). Exact smooth-sheet geodesic hypot(s,t), not exact geodesic on the polyhedral triangulation. Grids 25,49,97 per axis, regular and jittered; seed 1729, independent uniform interior jitter ±.29 cell per axis; alternating cell diagonals. All methods use identical triangles and source in each case.

Displacement along analytic normal (dy/ds,-dx/ds,0), compact Wendland field h=.018*max(1-d/.19,0)^4*(4*min(d/.19,1)+1). Protected mask oracle distance >=.24 m. Before execution gates: peak error <=.05 mm, protected displacement <=.001 mm, min triangle normal dot >=.8, in-support distance RMS <=12 mm, in-support displacement RMS <=2 mm. No relaxation. These are DV36 fixture gates, not a replacement for DV24/DV30-DIR or GE06 position/normal/curvature gates.

Methods: Euclidean chord; weighted Dijkstra on actual triangle edges; heat FEM with piecewise-linear basis gradients, lumped mass M, stiffness K=sum area*grad(phi_i)·grad(phi_j), time mean unique edge length squared, solve (M+tK)u=source impulse, X=-grad(u)/norm(grad(u)), solve K phi = sum area*grad(phi_i)·X with phi(source)=0. Clamp negative distances to zero (no negative minima observed in matrix). Natural boundary; one connected component. No intrinsic Delaunay preprocessing. Original synthetic implementation, no external code copied.

## Executed evidence
Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0. 36 cases; all results retained. Six new unit tests passed (compact support, source/reference, protected-sheet negative control, heat invariance under rigid transform and uniform scaling, full matrix). 13/13 GE06 unit regressions rerun. Historical full suites not rerun.

| Method | Pass/12 | Worst protected leak mm | Worst distance RMS mm | Worst brush RMS mm | Min face normal dot |
|---|---:|---:|---:|---:|---:|
| Euclidean | 0 | 15.793497 | 5.200816 | .108190 | .973825 |
| Dijkstra | 2 | 0 | 15.751404 | .730121 | .721507 |
| Heat | 12 | 0 | 5.192718 | .367895 | .975758 |

All 12 heat cases passed. Graph passes only both 25x25 jittered cases; 97x97 jittered cases fail normal gate (.721507 cylinder, .77453 hairpin). Regular graph distance RMS did not converge to zero over three tested levels. Heat RMS cylinder regular 5.050/2.606/2.121 mm; hairpin regular 4.765/2.501/2.075 mm. Heat runtime slower than edge graph on this isolated run; no hardware benchmark. Euclidean small in-support errors conceal large protected-region leakage. No universal claim.

Blender 5.3 RC f78a5e153839: six native Workbench vertex-color renders of 49x49 jittered cases, then six revised with flat diagnostic light and camera aimed toward the opening. First round cropped cylinder and obscured support. Revised orange displacement on protected blue opposite sheet visibly identifies Euclidean leak. Diagnostic render, not clay/zebra/Class-A or independent assessment. No Godot/GLB, continuous intersection, clearance, production pipeline, scanner, industrial reference or independent critique executed.

## Confirmed scoped lesson
When trustworthy chart metric unavailable, compare mesh-intrinsic methods against an independent oracle on folded layers; heat method is a useful candidate, but not a universal winner. Test normal preservation, distance RMS and maximum, protected displacement and multiple resolutions/irregular triangulations. Dijkstra can be biased by edge directions even with zero leakage; refine direction or use an intrinsic solver rather than assuming denser mesh fixes it. For separate components enforce explicit connectivity/barriers; this heat implementation only tested one connected component. Test self-intersections, thickness, clearance, curvature and SubD survival separately before production. DV26 industrial and DV29 independent critic remain open; no full vehicle.

Reference: Crane, Weischedel, Wardetzky, Geodesics in Heat, DOI https://doi.org/10.1145/2516971.2516977 ; https://doc.cgal.org/6.1/Heat_method_3/index.html (method studied, not CGAL integration).

## Local evidence identifiers
Local package APEX_DV36_CHECKPOINT.zip, 28 entries, CRC PASS, SHA256 b4e3c15d31bac1ca9de8943ca7ff7c2aee6d9710236d803c0101bc15a440145d. Not hosted here. Contains original Python source, protocol, 36 numerical results, logs, native renders and manifest.
- experiment.py 61d963bb07b289ce61281788be7feb1612e053c609f9f7ed4c282c1b5693bf00
- protocol.json ff3a9d7cacced3ad21db063be811ac619a3447c6928d2ab831d66952e46b68b3
- results.json a20613b6df4b9a6cb307f6e4dcb0cb63d1b6fc25474c9a693a8256e228134b65
- tests.log 408b0510481bacda740732e14cc03ab4bc2c154500ae491b8392eb439343d581
- ge06_regression.log de5599659ee809ac0d9c9b411abcf28675ef04570902c0a1b005cc89b3e4c1e1

Reproduce locally: python experiment.py; python -m unittest -v test_experiment; python prepare_visual.py; blender -b --factory-startup --disable-autoexec -t 4 --python-exit-code 1 -P native_diagnostic.py -- "$PWD"; same command with native_diagnostic_revision.py. No private files, binaries or images published.
