# Renaissance DV46–50 repair R01 — 2026-12-10
Research only, no production, merge, autonomous editing or model-weight update. Historical rules and counterexamples retained.

## Directional feature segmentation
Preserve original 25-degree strong-edge detector. Add 8–25 degree candidate if its angle is >=3 times median incident angles and >=3 times median nearby parallel laterally-offset edge angles (two rings, absolute dot >.9, offset >.1 candidate edge length), and connected chain has >=4 edges. Initial isotropic candidate produced 80 false positives on coarse smooth curved fixture; failed code and results preserved. Directional revision fixed this exposed development fixture. Six crease cases old 24/122, new 122/122, no FP; four smooth controls zero FP. Ten rigid/permutation invariance checks. Five historical actual geometry fixtures reprocessed, identical 78 sharp edges and patch counts. DV48 revised routing uses updated patch count; shallow crease -> SEGMENT_FIRST, smooth disk with corners -> harmonic_quad, production -> ABSTAIN. No universal feature inference: <8-degree, short, nonaligned features or coarse smooth geometry may remain ambiguous. Geometric segments not semantic anatomy.

## Reference-conditioned inspection
Explicit smooth_target intent and registered nominal height chart, 17x15 reference samples, bicubic interpolator. Absolute height residual >2mm + declared reference uncertainty (0.5mm in tests). Caller must establish registration and total uncertainty; max sampled interpolation error on 1000 separate random validation locations 0.005159616mm, not a global bound. Nine controlled cases passed: 615/615 defect core vertices (>3mm), zero background (<1mm) false positives. Clean organic A 1414 -> 0 flags, B 1564 -> 0. Organic shapes with added defects also passed. Unknown intent, absent reference or excessive uncertainty -> REVIEW, intentional_feature -> PRESERVE; empty REVIEW flags do not establish clean geometry. No geometry mutation. Original 2mm detector and its previous evaluation unchanged; new method explicitly handles uncertainty, not a retrospective gate change. Cannot infer artistic intent from geometry alone.

## Actual execution
10/10 new unittest methods, 13 previous ZIP archives CRC checked and 113/113 prior artifact verifier tests rerun (not complete regeneration). Blender 5.3 RC and Godot 4.7.2: 19/19 GLBs imported each, 49424 total triangles, matching counts and no degenerates at 1e-12 m². One Blender Workbench render, six panels. No global CCD, PBR, UV2, LOD, FPS, independent art or E0/full Evolution suite. All exposed cases are regression fixtures, not blind holdouts. DV26/DV29/general DV38, semantic interpretation and DV51–55 remain open.

## Local reproducibility
APEX_Renaissance_Repair_46_50.zip: 68 entries, 1804038 bytes, SHA256 659ccf293547ae10b124aef4e18039c0092314f5402a92cb3925de31a630903e; CRC and manifest verified. Archive local, not publicly hosted.
Commands: sha256sum -c protocol.sha256; OPENBLAS_NUM_THREADS=1 python experiment.py; blender -b -t 4 --python-exit-code 1 --python native.py; godot --headless --path . --script verify_godot.gd; python -m unittest -v test_repair. Optional regressions.py requires prior local archives.
| File | SHA256 |
|---|---|
| repair.py | 410cb909c847c603d1c176f1348871d2cda124503548b9a111772bac52368397 |
| repair_initial.py | cfc4b7fa914300b387da480728ce28c2e6eedb7fe8d33afa6d458e2e9184b22d |
| renaissance.py | f1e7d9d153d8ed56f68085b53a0584791b268e7962f6134ecca352014ddf0ba6 |
| experiment.py | 5c3cf3eb5cf0c389c6d0a57ff1005021a580674c8b08503e8bae1cbc8b0c5495 |
| protocol.json | 302163255c72f3833f441c5babd33e72af92fc9698662c442ba5726fc11662ec |
| results.json | 764480015c87590d43dddcb873fadc27bedff422e43a93830ca50401c1f525c2 |
| results_initial.json | 43fea2187016fbe3beff76d14690620f2be5c5ca22d61ab601da09a05b4a66fb |
| tests.log | b728e74e17b6fb76ac1baf6ca2ed2fff56a94fdcd69cf5e2bc0427221cb3078e |
| regressions.json | 5cef789dd37d7dbac5c365c7ad0dc38950b16270bc588d0f30658bea4ca93449 |
| blender_import.json | cee9b261756b092fef88d8b9ccd59819dcca3c84f74e3df2b18c5b82ac9b569e |
| godot_import.json | a679109a1f674f40423f6abe4ead6d8712a4222a1ea81065db569054c30b8928 |
