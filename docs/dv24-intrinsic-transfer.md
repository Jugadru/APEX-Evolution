# DV24-T01 — intrinsic localization on folded developable sheets
2026-12-09 | Experimental, scoped synthetic evidence. Parent artistic memory: c00555035d5f0c27626c09901396e79cadd8756c (PR #4).
## Question
DV24 warns that compact support measured in XY can modify another layer. Compare XY, ambient 3D Euclidean, eight-neighbor mesh graph shortest paths, and intrinsic distances in the unfolded chart on two original folded planar strips (seed on opposite sheets in A/B). No vehicle, third-party model, textures or binaries published.
## Frozen criteria
Peak 35 ±0.05 mm; off-support displacement <=0.001 mm; minimum original/deformed triangle normal dot >=0.8 (DV24); additional vertex field error <=0.5 mm. Radius 0.23 m, grid step 0.02 m. Half-lengths 0.4/0.5 m; gaps 0.04/0.06 m; seeds x=0 on top and x=-0.1 on bottom. Support function w=(1-r)^4(1+4r) for normalized distance r<1, zero otherwise. Generator uses cumulative strip lengths; separate NumPy oracle uses closed-form unfolded coordinates and polynomial 1-10r²+20r³-15r⁴+4r⁵. Criteria were written and hashed before execution.
## Actual native evidence
Python 3.13.5, NumPy 2.3.5, Blender 5.3 RC f78a5e153839. Eight meshes saved and reloaded, 8/8 polygon connectivity identical. Three Workbench PNG renders saved; EGL warnings did not stop execution. No GPU performance claim.
| Method | Off-support A/B (mm) | Worst field error (mm) | Overall |
|---|---|---:|---|
| XY | 35.000003 / 35.000000 | 35.000003 | 0/2 |
| Euclidean 3D | 27.638077 / 21.346290 | 27.638077 | 0/2 |
| Graph8 | 0.000000894 / 0.000001341 | 1.852561 | 0/2 |
| Unfolded | 0.000000894 / 0.000001341 | 0.0000035771 | 2/2 |
Minimum normal dot for unfolded: 0.94403513; peak A/B: 35.000000149 / 34.999998808 mm. Graph8 passes locality 2/2 but fails field fidelity.
## Skill card
DV24-T01 — demonstrated in two known developable strips only. When protecting neighboring folded layers, use intrinsic distance, not ambient distance; for an available exact isometric chart, use its metric. Edge-graph distance is a candidate approximation, not an exact geodesic. Counterexamples: XY and ambient 3D deform the opposite layer; graph8 introduces directional bias. No automatic promotion to arbitrary curvature, joints, global thickness, intersections, actual vehicle panels, or Class-A. Cases designed in the same session; not blind; do not treat as future heldout. No online learning or weight updates.
## Autocritique and gates
Oblique render hid the opposite layer and text was hard to read. Two edge-on views added; model not changed. Oracle is separate code with same mathematical reference, not an independent human critic. No Godot, DV26, DV29, legacy Evolution suite or ACA.01 R07 executed in this isolated experiment. Prior gates remain unchanged.
## Reproducible local evidence
Archive APEX_Evolution_DV24_T01.zip, 19 entries, 1700106 bytes, CRC and 18 manifest hashes checked. SHA256 b6833d775e41c8ee1cf43e5e0aae85648716fada54660c70220d3da27071035b. Archive delivered separately, not uploaded to the public repository.
Commands in fresh directory: sha256sum -c protocol.sha256; python experiment.py; python oracle.py; blender -b -t 2 --python-exit-code 1 --python native.py; blender -b model.blend -t 2 --python-exit-code 1 --python readback.py; python oracle.py; blender -b model.blend -t 2 --python-exit-code 1 --python side.py.
Protocol SHA256 b27262652d8f72b241f534f4448ac68d2b233328b941a47e2f3528156ea863df.
Generator SHA256 e64b262785542dc3f738a29c98c9a527af1b0f3f60415712993a0a432a1638b2.
Oracle SHA256 0fdcea6300d73607fc5866893eed1aadb1d19719592d500deec9e62bf21f1f7c.
Native result SHA256 75b8df7ae001fb3ab6bc2739341c7cc413e62cb2fb10ecba95a121df7dc66b05.

## Concurrent evidence reconciliation
During this work PR #4 advanced to 7bc2479e3f2eaefd22b3fc52eeeaa52dbdaa435f. Recovered both updated artistic files, DV30–35, DV30-DIR, DV28-XYZ-T01, and PR #5 DV24-L1 and PR #6 DV30-RES. DV24-T01 is complementary native persistence evidence on two polygonally folded strips, not a newly discovered universal technique or a replacement of the related analytic studies. DV24-L1 reported intrinsic 4/4, edge graph 0/4 overall; DV30-RES reported locality 12/12 but distance accuracy 0/12. DV30-DIR also distinguishes RMS from maximum error. The industrial and art gates remain open. To avoid conflicting edits to the evolving central memory, this PR adds a separate report only; no changes to the current PR #4 branch or other PRs.
