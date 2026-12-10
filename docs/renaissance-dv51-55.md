# Renaissance DV51–55 — feature topology, calibrated digital references and constrained feedback
2026-12-10. Research only. Prior catalog recovered at af1e995c5f629239c3020f26e2b6ea41657c4b8f (565 records). No full car, production promotion, merge, model weight update, private assets or independent art certification. DV26 physical reference, DV29 independent art and general DV38 remain open.

## DV51
Three new synthetic panels, shuffled vertices and faces, no source UV supplied; four ordered corners provided. Revised feature detector found 32 crease edges per panel. Detect seam endpoints, split into two harmonic disk charts, parameterize boundaries by arclength and weld 25 corresponding seam vertices. 12+20 quad rows, same 768 quads as conventional harmonic chart. 500 reserved analytic evaluation points per case.
| Case | Conventional RMS mm | Feature RMS mm | Feature max mm | Seam sample max mm |
|---|---:|---:|---:|---:|
| shoulder | .179053 | .016520 | .051971 | .058439 |
| return | .469658 | .322355 | .627939 | .176440 |
| twisted | .427563 | .080613 | .242342 | .066426 |
3/3 pass frozen RMS <=2 mm, max <=8 mm, normal P95 <=8 deg, seam gap <=.05 mm, sampled seam coverage <=1 mm, triangle area >1e-12 m²; P95 <=1.920664 deg, gap <1.5e-13 mm, Euler 1, incidence <=2. Equal face budgets. Baseline feature coverage diagnostic uses detected edges, not registered seam, so no universal ranking. Four corners supplied, endpoints ordered by proximity and 12/20 row allocation fixed. Only single boundary-to-boundary crease, not arbitrary branching, symmetric Hausdorff, global intersection or professional edge flow.

## DV52
Synthetic registered projected point landmarks (not photographs), 3 known calibrated pinhole cameras, 143 training locations, Gaussian .08 px noise, DLT triangulation and cubic smoothed tensor spline. Separate 500 analytic sample locations and two reserved camera views per case. Frozen RMS <=2 mm, max <=8 mm, reserved reprojection RMS <=1 px. 
| Case | RMS mm | max mm | reserved reprojection RMS px |
|---|---:|---:|---:|
| crown | .240302 | .660087 | .113455 |
| return | .354071 | .707209 | .174459 |
| saddle | .315228 | .663320 | .132661 |
3/3 PASS. Duplicate cameras rejected (zero parallax); intentionally shifted correspondence rejected (max training reprojection residual 215.771257 px). Gates: minimum 3 degree best pair parallax, max training residual 1 px, positive depth. Calibration, correspondence and grid supplied, not inferred.

## DV52 / DV54 — digital source proxy
Local licensed user-provided BMW 1 Series M In Cycles by mikepan, CC BY-SA 3.0, original license URL http://www.blendswap.com/blends/view/22790. Same roof area previously studied, smaller subset, not independent unseen source. Native evaluated carShell BVH ray casts in Blender. 143 registered training points, 500 random reserved locations, 429/429 training and 1000/1000 reserved camera-point shell visibility checks, known digital cameras. RMS .190762 scene milliunits, max .498975 scene milliunits, reserved reprojection RMS .050006 px. Physical scale not verified. Not actual image feature extraction or full scene occlusion audit. No third-party mesh, source coordinates, source images or fit coefficients published. Generic optional local scripts and scalar metrics only.

## DV53
Three synthetic panels with 12 mm compact normal deformation. Reconstructed reference, threshold 2.5 mm, boundary protected. Direct replacement in flagged region: RMS 1.318840 to .252842/.279514/.261470 mm, 78.81–80.83% reduction, reserved reprojection reduction 78.32–81.18%, outside change zero. Visual inspection showed a residual ring at repair boundary.
Additional predeclared candidate gate: max neighboring edit vector difference reduction >=10%, retain original RMS reduction >=60%, max error <=3mm, heldout reprojection reduction >=60%, no outside-mask movement. First smoothstep taper (2.5–4 mm) FAIL 0/3, gradient worsened 11.97–19.59%. Preserve failed artifacts.
Second candidate (development fixtures now exposed): bound-constrained linear least squares of scalar displacement coefficients on flagged vertices, target residual <=2.2 mm at flagged points, graph regularization + .15 fidelity. 3/3 pass. 
| Case | Direct max edit difference mm | Optimized mm | Optimized RMS mm | Reserved reprojection reduction |
|---|---:|---:|---:|---:|
| crown | 5.409655 | 3.989567 | .425986 | 68.10% |
| return | 5.367449 | 3.913941 | .476087 | 62.92% |
| saddle | 5.361865 | 3.910787 | .456038 | 64.97% |
Max geometric residual <=2.478278 mm. Zero outside-mask movement; more residual than direct replacement. The displacement-gradient metric is not surface curvature, continuity or Class-A. Visual ring diminished, not proven absent from all views. No global CCD, no arbitrary intent inference.

## DV54 / DV55 disposition
Related synthetic families plus digital source proxy; generalization only within this scope. Controlled numerical integration PASS; independent industrial artistic assessment NOT_RUN, production BLOCKED. Physical calibrated photographs, independent art review, full vehicle collision, UV2/LOD/PBR, GPU performance remain open. E0/full Evolution source-branch suite NOT_RUN. All exposed cases regression-only, not future blind holdouts.

## Execution / archive
14 prior ZIPs CRC checked, 123/123 historical verifier tests rerun (not complete regeneration), 12/12 new checks. Blender 5.3 RC f78a5e153839 (six binary parts SHA verified), Godot 4.7.2 ed1daf0bf: 24/24 native GLB imports per engine, 53664 triangles, zero degenerate by 1e-12 m² threshold in Blender/Trimesh readback. Three editable 768-quad feature cages and other editable comparison meshes, three Workbench renders inspected. EGL/Vulkan warnings did not prevent output. Godot count/readback only; no FPS. Python NumPy 2.3.5/SciPy 1.17.0/Trimesh 4.11.1. Local APEX_Renaissance_51_55.zip: 93 entries, 4655222 bytes, SHA256 cc7b199a366d94064c714104a465c19d118e14292636fa9582fc5bce5df0b320. CRC and 92 manifest entries verified. Not hosted in public repo.
Commands in archive: sha256sum -c protocol.sha256 feedback_protocol.sha256 optimized_protocol.sha256 digital_protocol.sha256; OPENBLAS_NUM_THREADS=1 python experiment.py; python feedback.py; python optimize_feedback.py; blender -b -t 4 --python-exit-code 1 --python native.py; godot --headless --path . --script verify_godot.gd; python -m unittest -v test_renaissance. Optional digital extraction requires user-provided original licensed archive (Blender --disable-autoexec); use digital_extract.py and digital_compare.py, keep extracted coordinates local. regressions.py needs prior local archives.
| File | SHA256 |
|---|---|
| experiment.py | 315b0d4b15532b13a5e0ffb36e56da2e11ff395c981c159bea5be56b5a5e40d0 |
| feedback.py | 1bcbcddd031cb60705d72ebf71172008a456b03013f1d65df254d9feba3b6e64 |
| optimize_feedback.py | 10e9bcbf64428fa437cd611c6f9e0a69b99e08ccbb63400fa12b9c3f2a021a05 |
| results.json | 5ec34ba2bf465d7148b2a02cb87a247bc32564521f9f2f6508dc62ba09dc7f25 |
| feedback.json | c208a7c8afd67caba5b80d1047663e18b75770a3d7eeaf05cdbed941f1749669 |
| optimized.json | 9abdb81f880b523e63ee8f2ec02d9ac69aba839fd0843d5b712b80a8bead2195 |
| digital_reference.json | e94012978849e3eca1240b5d4c67dc93fccc44fb5b5a6b104f22ab8de0bf1d43 |
| tests.log | 1489444eb734f53ce5d93c6a424d8ca140767c7d25146a3037acdf12833db219 |
| regressions.json | 3a965b15f91a016e7abfb8584e7a73f7975edb464b2fba491810be742e46c1d6 |
| blender_import.json | b1805c213295ca4298555f9cf18c04ea1f501875a86afd07a4f9ef71aed8add4 |
| godot_import.json | 06f6aa719fe3e8fc1297f06d5f2b5b8040ffe34ac21cd3fd2842ca8017b1fc2b |
| protocol.json | 21d004444eeaaab88552ed8c379a96c6625d113079249815e5c47abb14fe190d |

References: https://doc.cgal.org/latest/Surface_mesh_parameterization/index.html ; https://visionbook.mit.edu/imaging_geometry.html . No external code incorporated. Next research requires more independent references and artist review, feature branching, better curvature-aware correction, robust registered-image observation and unknown intent abstention. Preserve existing gates and negative controls.
