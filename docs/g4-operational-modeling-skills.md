# G4 operational modeling skills — recovered checkpoint evidence
2026-12-09. Research-only technical handoff, complementary to Da Vinci and the central artist catalog. No private sources, assets, geometry, images or binary files published. This is operational knowledge, not AI model-weight training.

## Provenance and verification
Three local G4 archives were opened and checked for ZIP CRC integrity; all three pass. G4.1 and G4.2 manifest checks: 9/9 and 11/11. The front-study archive lacks a separate SHA256SUMS manifest. Recomputed aggregate counts from the original per-object JSON match their reports. Read the original generator function definitions, README files and G4.2 native verification source. Historical native execution is documented in those archives; Blender and Godot were not rerun for this documentation task.

| Local archive | SHA-256 |
|---|---|
| APEX_G4_Professional_Surface_Demo.zip | 42f5e1095f0b956c9c5b7c6497b8b7d92d42f687bf7c1be4867938b630330370 |
| APEX_G4_1_GT_Concept.zip | eeceb0b8fda5dabda9d481af0c4ba93b38527d33fc288a50c966ad6bf8b21d06 |
| APEX_G4_2_Sculpted_Bodywork.zip | 52ab1683cce362f7b9ff5bce128d4b0c638dd61f7ed606b24504d81b847013f3 |

| Historical checkpoint | Meshes | Control vertices | Source quads | Evaluated triangles | Triangles below 1e-12 scene area |
|---|---:|---:|---:|---:|---:|
| Front study | 60 | 5661 | 4813 | 91256 | 0 |
| G4.1 | 129 | 11916 | 10165 | 218460 | 0 |
| G4.2 | 144 | 13270 | 11257 | 287828 | 0 |

Scene units intended as metres, not independently physically calibrated. Historical Blender 5.3 RC f78a5e153839, Cycles CPU. Reports and archive integrity checked; no new native measurement. All six skill records below are PRELIMINARY transfer leads, not independent artistic approval or general-purpose validated operators.

## Reusable operational cards
| ID | Technique / reported evidence | Reuse rule and counterexample |
|---|---|---|
| G4-OPS-01 | Editable quad surface cages with Catmull-Clark and Solidify. Front study 4813 quads, 91256 evaluated triangles, native beauty render and source cage diagnostic. | Choose semantically meaningful surface coordinates; inspect evaluated edges, thickness, curvature and seams. Cage overlay is not final topology. Relate DV18/DV22/DV25; avoid regular grids as universal. |
| G4-OPS-02 | Derive independent panels and recessed lamp/duct elements from parametric flank surfaces; G4.2 reports two doors, two duct wall/back assemblies and two lamp pockets. | Audit actual aperture, signed gaps, wall thickness, connectedness and movement. Name/existence checks do not prove function. G4.1 decorative door/side intake are counterexamples. Relate DV03/DV07/DV14. |
| G4-OPS-03 | Protected-region regression: native verifier hashes evaluated world positions (little-endian float64 XYZ) and polygon vertex-index sequences with polygon lengths, keyed by object name; 59/59 selected front meshes identical G4.1 to G4.2. | Freeze explicit protected ID manifest and counts, fail on missing objects and inspect transform/evaluation. Hash includes topology/order, not UVs, normals, tangents, material, physical clearance or render equivalence. Historical script selects names by prefix 01–17 and writes report; caller must assert results and count, not trust exit code alone. |
| G4-OPS-04 | Anatomical blockout before detailing: front module then complete shell/canopy, independent wheels, rim/rotor/hub/spokes/fixed caliper. | Establish wheelbase, axle centers, silhouette and interfaces first. G4.1 rear mirror mounts revised after render; cabin seam and rectangular door/duct remain weak. No suspension/rig or physical design certification. |
| G4-OPS-05 | Multi-view native render and density audit: G4.1 revised run and G4.2 each report three Cycles CPU views; first G4.1 attempt timed out. G4.2 evaluated triangle count grew 31.75%. | Preserve failed runs, compare matched cameras/lighting and inspect clay, zebra and close-ups. Audit density per component; no automatic quality or performance claim. Three views are not calibrated independent evaluation. |
| G4-OPS-06 | Read-only professional-reference workflow: Spectral BLEND inspection recorded object/face/modifier counts; source archive declared CC0 and file identity was checked in original session. BMW27 and DrivAer only archive/header inventory, reuse rights unresolved. | Check file-specific rights and provenance before downloading or importing. Learn methods, not copy meshes. Audit allocation of geometry, modifiers, UV and material structure; do not assume a procedural reference is professional-certified. No third-party geometry reused. |

## Practical recovery and decision order
Read ARTISTIC_MEMORY.md, ARTIST_SKILL.md and the latest catalog, identify matching DV skills and negative controls. Read destination AGENTS.md and current gates. Recover immutable original G4 archive by hash in an authorized private environment. Separate reference, training and heldout views, freeze acceptance criteria. Use a small isolated component first; do not extend a full car unless authorized. Compare candidate representations and use protected-region tests. Preserve editable source; apply export, UV, tangents, LOD, baking and Godot gates separately. Record failures and evidence; do not expose private assets or overwrite a baseline. These six records do not close DV26 or DV29.

## Reproduction pointers (local only)
Historical generator scripts: build_demo.py, build_gt.py, build_g42.py. Run with Blender background, --disable-autoexec, -t 4, --python-exit-code 1, --python <script>. Inspect scripts before executing. G4.2 verification: blender -b --disable-autoexec -t 4 --python-exit-code 1 --python verify.py -- <baseline.blend> <candidate.blend> <verification.json>. Explicitly validate all boolean checks and protected count 59. Native regeneration, clearance, intersections, optics, UV/LOD, PBR, Godot and independent art remain unverified in this recovery. No production promotion, no automatic merge.
