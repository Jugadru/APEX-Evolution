# DV02-WORLD-T01 — world-space seam curvature (analytic synthetic transfer)
2026-12-09. Complement to DV02 and DV28, not a new numbered phase or FORGE promotion. Operational memory only; no mesh/native/visual/production certification or model-weight change. No private source or assets.
Recovered PR #4 at 7bc2479e3f2eaefd22b3fc52eeeaa52dbdaa435f, plus PR #5 DV24-L1, #6 DV30-RES, #7 DV24-T01, and PR #3 discovery report. Read later updates DV30-DIR and DV28-XYZ-T01. Cross-reference separate branches rather than overwrite records.
Hypothesis: geometric continuity requires comparison in a common physical frame, not equality of raw chart derivatives. Equal principal curvature values alone cannot detect rotated anisotropy at a point.
Frozen experiment gates: position <= 1e-9 m, oriented normal angle <= 1e-7 rad, spectral norm of world tangent curvature tensor difference <= 1e-8 m^-1. These synthetic analytic tolerances do not replace historical gates. 41 matched stations per seam, regular polynomial graph with analytic derivatives, known chart mapping. Compute QR of tangent Jacobian J=QR, tensor S=Q R^-T II R^-1 Q^T. Compare hierarchical G0/G1/G2 at matched points.
Execution: Python 3.13.5, NumPy 2.3.5. OPENBLAS_NUM_THREADS=1 python experiments/dv36_seam_jets.py. Exit 0; 6 seam classifications plus independent origin Hessian and rotated anisotropy assertions. Source Git blob 99f74b5f494343476ad59e802c84f09dbd46c64c matches locally executed file. Output SHA256 8ff614b2b7cb4a52fc632b936a503f26b0fcee4caffcfae61e70ca5fb14b16d9.
| Case | Expected and observed | Position m | Normal angle rad | Tensor gap m^-1 |
|---|---|---:|---:|---:|
| Same chart | G2 | 0 | 0 | 0 |
| Nonlinear scaled/sheared chart | G2 | 0 | 0 | 2.2292e-15 |
| Curvature jump | G1 | 0 | 0 | 1 |
| Normal jump | G0 | 0 | .0997225 | .178471 |
| Position gap | FAIL G0 | .001 | 0 | 0 |
| Reversed winding | G0 | 0 | pi | 3.27386 |
Reparameterized case raw second derivative difference 5.54846 (parameter-dependent), despite geometric equality; comparing raw jets alone would incorrectly reject. Rotated anisotropy at a point: equal curvature eigenvalue sets but tensor difference 2.4 m^-1. The origin graph Hessian is an analytic independent check of tensor construction. Fixtures are exposed regressions, not blinded tests.
Skill confirmed only for these regular analytic jets: match physical seam points, orient normals consistently, compare full world-space curvature tensor rather than raw parameter derivatives or only eigenvalues. Autocritique: assumes exact jets and known correspondence, no degeneracy/conditioning or finite-difference convergence test; neither 41 stations nor equal tensor samples certify entire arbitrary joins. Next test nonlinear curved/non-graph surfaces, reversed seam correspondence and near-singular charts with independent differential oracles and native mesh inspection. Respect DV28-XYZ-T01: even matched boundary jets do not prove a regular interior. DV26 physical calibrated reference and DV29 independent human review still pending. E0, previous full regression suites and native tests NOT_RUN in this isolated math task.
Reference: https://www.math.ucla.edu/~sucharit/120A-notes.html (normal curvature and patch-invariant second fundamental form); no external code copied.
