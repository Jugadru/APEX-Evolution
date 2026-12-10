# Prometheus DV56–60 — original intake assemblies and socket details
2026-12-10. Research only. Recovered 611 artist records at f56fb30565945cd2bf97b5384223e0d7ddc6a885. No full car, production promotion, merge, private asset publication or model weight change.

DV56: two original intake concepts (GT and prototype), each with parent hierarchy, closed curved duct and separate rear adapter. Duct lengths .36/.29 m; nominal inner entrance widths .57/.45 m. Each duct 6144 editable quads, adapter 2688. 4 mm axial gap; shifting adapter 4 mm violates frozen 3.01 mm gate. Native Blender assembly GLB readback preserves two parented mesh objects. No mounts, seals, attachment function, CFD or actual manufacturer fidelity.

DV57: variable squircle sections with offset, twist, contraction and expansion. Two quintic ease bands, scalar endpoint first/second derivatives exactly zero, sampled range [0,1], linear endpoint derivative 1. Section curves not full surface G2 or Class-A.

DV58: shared-ring closed shells, rounded entrance/exit, four closed oriented single-component meshes, Euler 0, positive volume. Paired section offset minimum 8 mm; 201 valid nested planar polygons per concept; sampled minimum boundary distances 7.982624 and 7.992542 mm. Not global 3D thickness or self-intersection proof. Intentional inner/outer joining at lips.

DV59: equal 24 axial intervals, 96 angular samples, 6144 quads each. Same-angle sampled axial interpolation RMS uniform to concentrated GT .282986 to .170983 mm; prototype .300184 to .180912 mm. Extra parameter-paired triangulated skin test with 6000 points per skin: GT .300585 to .193363 mm, prototype .309666 to .198878 mm; feature max 1.067590/.986592 mm. Initial audit used wrong outer diagonal following winding reversal, corrected and rerun without changing thresholds; initial script and results retained. Standalone export diagonal only, no bidirectional Hausdorff or universal adaptive allocation claim.

DV60: two closed oriented genus-zero blind hex socket heads, nominal cavity depth 12.5 mm. Initial exact nominal formula only construction precursor. Revised unknown radius and phase fit from 24 synthetic noisy radial samples (sigma .015 mm) by nonlinear least squares; 1000 separate analytic angles. Circle RMS .393438/.531764 mm vs hex .003320/.002048 mm; max .007260/.003141 mm. Hex family and axial profile supplied; no real industrial metrology, thread, torque, tool seating or strength. Initial Blender smooth shading distorted socket flats; corrected to flat shading for planar surfaces and recess facets. Initial render retained. Standalone Trimesh GLBs geometry-only, no equivalent shading claim.

Execution: Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, Trimesh 4.11.1, Shapely 2.1.2. 135/135 historical verifier checks from 15 CRC-checked archives (not full regeneration), 10/10 new checks. Blender 5.3 RC f78a5e153839 and Godot 4.7.2 ed1daf0bf: 8/8 imports each, 74496 triangles across GLBs including duplicated components in assembly exports, zero triangle areas <=1e-12 m² in Blender and Trimesh readback. 17664 editable quads in four meshes; 3 final Workbench renders. Vulkan/EGL warnings did not prevent rendering. Godot counts only, no FPS. E0/full Evolution suite NOT_RUN. No global CCD, UV2/LOD/PBR, independent art, real calibrated reference or production homologation. DV26/DV29/general DV38/DV55 remain open. DV61–65 not executed.

Local archive APEX_Prometheus_56_60.zip, 5969159 bytes, SHA256 c7a7bc06bf64fd366146cc9059f5fc87ad14ce0798fe5c55cba6f00f85e757b1. CRC and 51 manifest entries checked. Not publicly hosted. Reproduce with sha256sum -c protocol.sha256 socket_protocol.sha256 section_protocol.sha256; OPENBLAS_NUM_THREADS=1 python experiment.py; python section_audit.py; blender -b -t 4 --python-exit-code 1 --python native.py; godot --headless --path . --script verify_godot.gd; python regressions.py (prior local archives required); python -m unittest -v test_prometheus.
| File | SHA256 |
|---|---|
| experiment.py | a3b8ad618f32ee6d5ee9a301cca34d90ce5082b5f56e75a4305fb05a7561e968 |
| section_audit.py | a932c92d84d8153b675d520e981ab42e92e865d731575ee9e25e7d66ac4e16da |
| results.json | 4545036d566631ffb7ad8ab6e492344ade915b55d112b7672caadfb0a9cce64c |
| section_results.json | 7c69713ebf2b2e5c607063588bca2f878d774cf2f2f0aef4a9526efef0f48161 |
| tests.log | 07b8b4e0e1dae31bf8c9c1cbbb7105396531534db9713cc45f8dffaf453345f9 |
| regressions.json | 4c08b24ac2982808b5217696030064a8df56746cfcad15616126fa70e0b4a185 |
| native.py | 45429df9e8724e56b246c54f5abcfebe8e2cf8705ab17fe1f6f04ae50df65377 |
| blender_import.json | 45f72e691eea4a932435fe057aaa1111c11a4bcecfdd3a76c3c6a0cbd335bfa6 |
| godot_import.json | f9683439b25ec7fe0fae23af8e787a2ec5209497e5d2c33250b9aea144c39616 |

Visual critique: coherent rounded openings and readable depth but generic flared scoops, not finished GT or prototype bodywork. Need real installation interfaces, asymmetry, ribs/flanges, seal and fastener seating. Retain negative controls and don't reuse exposed cases as blind validation. References: https://docs.scipy.org/doc/scipy/reference/generated/scipy.interpolate.BPoly.from_derivatives.html ; https://docs.blender.org/manual/en/4.5/modeling/modifiers/generate/bevel.html . No external code incorporated.
