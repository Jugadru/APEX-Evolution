# DV24-L1 — locality on a folded developable surface (synthetic)
Date: 2026-12-09. Base c00555035d5f0c27626c09901396e79cadd8756c (PR #4). Research only, no assets or production changes.

## Hypothesis and method
A compact brush based on projected XY or Euclidean XYZ distance can affect a different layer on a folded surface. Compare those metrics to the exact intrinsic chart distance and 8-neighbor edge-graph Dijkstra using the same sample grid and Wendland-style weight from DV24. Original U-shaped strip comprises two planar legs (0.8 m) and a semicylinder of radius R, parameterized by arc length s and transverse y. Its first fundamental form is the identity away from piece boundaries (which are C1), so the unfolded rectangle gives intrinsic distances exactly. No fit or training. Center snaps to nearest grid sample. Displace along analytic normal.

Frozen thresholds: 35 mm peak ±0.05 mm, 230 mm support, outside-support displacement <=0.001 mm, min sampled normal dot >=0.8; additional max displacement error against exact intrinsic brush <=1 mm. This is an experiment-specific gate, not a replacement of DV24 or production criteria. The intrinsic comparison to itself is by construction, not an independent reconstruction test.

## Execution
Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0. Command:
```
OPENBLAS_NUM_THREADS=1 python experiments/dv24_folded_locality.py
```
Exit 0; three aggregate assertions. Source Git blob 4f3983aeda19fb114e9941f3446cb029f16ee44b matched local git hash-object after upload. Local result JSON SHA256 7827cb08236a128ef8c44e467f611a2d5efe8528363f9ea4eb6165227d540a6e.

| R (m) | center requested (m) | grid | XY leak mm | XYZ leak mm | intrinsic leak mm | graph leak mm | graph max shape error mm |
|---|---|---|---|---|---|---|---|
| .04 | .30 | 321x81 | 35 | 15.141071 | 0 | 0 | 3.653383 |
| .09 | .43 | 321x81 | 35 | .322874 | 0 | 0 | 3.397837 |
| .06 | .72 | 321x81 | 35 | 5.652726 | 0 | 0 | 3.553724 |
| .06 | .72 | 641x161 | 35 | 5.652726 | 0 | 0 | 3.561090 |

All peaks exactly 35 mm at source. Intrinsic min sampled normal dot across cases 0.937455; all methods meet the normal-dot gate in this experiment. Total method evaluations 16: intrinsic 4/4 PASS, XY 0/4, XYZ 0/4, graph 0/4 (shape error). Three configurations, fourth is resolution repeat, not four independent examples. All exposed cases now regression fixtures.

## Skill card
DV24-L1 CONFIRMED within analytic developable-strip domain: prefer intrinsic chart metric when a valid isometric unfolding exists; reject XY/XYZ locality as universal; graph-only distance can prevent leakage yet introduce direction-dependent shape errors. Refinement alone did not eliminate graph error in the repeated case. For arbitrary curved meshes, compare surface geodesic algorithms and distortion-aware parameterizations against independent oracles; no general skill promotion.

## Limits / next gates
No global thickness, collision, topology, subdivision, visual, UV, native Blender/Godot or production test. No G4.2 changes. DV26 industrial calibrated fit and DV29 independent artistic assessment remain NOT_RUN. Existing PRs #1–4 untouched; no merge. PR #4 branch has only docs and README, so the separate PR #3 unit/E0 suites were not rerun or claimed. No model weight update. Public original synthetic code and technical documentation only.
