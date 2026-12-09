# APEX Shape Language 0.2–0.6 — operational skill recovery

2026-12-09. Baseline 02216c695cbafdc501760acf049bfa3cc81b17b5. Five local ZIP CRC checks and 420 top-level SHA256SUMS entries verified; nested entries can duplicate earlier files. Historical README and test logs inspected. No fresh geometry suites or native imports run for this cataloging task. Historical distinct Python totals: 18, 31, 50, 65, 78 (not additive). Native versions Blender 5.3 RC f78a5e153839 / Godot 4.7.2 ed1daf0bf. Local archives not published. DV30-STEINER already indexed, do not duplicate. No weight change or production approval.

| Archive | Manifest entries | SHA-256 | Historical entry points |
|---|---:|---|---|
| APEX_Shape_Language_0.2_Surface_Network.zip | 21 | 461b861c3f9b6d7cf786c21d1232817c038c2126c412ea00a6ad70a143cb87fc | verify.py; tension.py |
| APEX_Shape_Language_0.3_Character_Lines_Surface_Critic.zip | 22 | 3af0b9ba0794e03f2bb960cabbf5bbdd70a017eddd3239d862285a93e681030c | verify03.py; evidence/adversarial.json |
| APEX_Shape_Language_0.4_Adaptive_Surface_Intelligence.zip | 84 | 2e25b6e010355d87a4cbfd46a7ccb62564943792fad4a1bad0e23121e2120b5b | verify04.py; run_mesh.py; run_local.py; verify_local.py; run_native.sh |
| APEX_Shape_Language_0.5_Cross_Patch_Sculpting.zip | 119 | e1059d55bd732b1049db6813d28d6c4b38386e98dad587e0e51545adc297fae6 | run_regression.sh; verify05.py; run_native.sh |
| APEX_Shape_Language_0.6_Functional_Sculpting.zip | 174 | e646d7f97e8ef6932ac86ace38e9bd2721b7ba82e51d5609f84533574751d62c | build06.py; compare06.py; verify06.py; run_native.sh |

## Cards
### ASL-OPS-01 — Semantic dependency graph
- Status: SCOPED
- Evidence: 0.2: control edit recompiles 3/16 nodes, retessellates 2/4 patches; cold/incremental OBJ equal. 0.3: 1/4; 0.5 global line: 3/4.
- Limits: Uniform cache only; assembly global, no eviction/cross-platform guarantee.
- Reuse: Hash semantic nodes and dependencies; verify cold/incremental equality.

### ASL-OPS-02 — Quintic boundary-jet transition
- Status: SCOPED
- Evidence: 0.2: 4/4 seams, position gap 0 m, second derivative gap 4.13e-15.
- Limits: Directed regular patches with shared transverse chart; not arbitrary G2 or injectivity.
- Reuse: Scale jets by span; inspect interior, world curvature tensors and mesh separately.

### ASL-OPS-03 — C2 does not ensure fairness
- Status: NEGATIVE_CONTROL
- Evidence: 0.2: span 1.0 to 1.35 raises fairing sampled curvature ~1.553 to ~2.564 m^-1 while retaining C2.
- Limits: Synthetic sensitivity; no independent artistic judgement.
- Reuse: Inspect interior and reflections, not just boundary jets.

### ASL-OPS-04 — Compact normal character line
- Status: SCOPED
- Evidence: 0.3: compact polynomial bump along cubic transverse path, analytic normal derivatives; seams preserved, no-feature OBJ identical to 0.2.
- Limits: Interior regular patch, parametric width, not a hard crease or collision guarantee.
- Reuse: Preserve protected regions and path; validate derivatives; recover DV24/DV30 for folds.

### ASL-OPS-05 — Intent-preserving width search
- Status: SCOPED
- Evidence: 0.3: 35 mm relief and path retained; peak curvature 168.45 to 58.55 and 371.81 to 56.49 m^-1 by different width edits.
- Limits: Known intent/base and six discrete candidates; synthetic limits.
- Reuse: Search smallest allowed edit, not indiscriminate smoothing; recheck seams.

### ASL-OPS-06 — Fixed grids miss microdefects
- Status: NEGATIVE_CONTROL
- Evidence: 0.3 narrow defect missed by 81x81 and 161x161 grids; 0.4 both miss all 13 reconstructed/new defects.
- Limits: Historical original parameters incomplete; later method has support provenance.
- Reuse: No alert is not a certificate; retain counterexamples.

### ASL-OPS-07 — Support-aware adaptive critic
- Status: SCOPED
- Evidence: 0.4 detects 13/13 synthetic defects, six inside intended region; nominal alerts 0/2; 3266 vs 25921 evaluations per defect.
- Limits: Known actual/expected supports and reference; heuristic convergence, no opaque-mesh/global certification.
- Reuse: Use support-aligned probes and expected profile; abstain for unsupported inputs.

### ASL-OPS-08 — Balanced conforming tessellation
- Status: SCOPED
- Evidence: 0.4: 9088/11706/13772 triangles; reserved sampled error <=0.292 mm and 6.55 degrees; gates 0.5 mm/8 degrees. Tensor/unbalanced/unseeded variants fail some cases.
- Limits: Known support, sampled not global bound, global rebuild.
- Reuse: Seed verified supports, balance 2:1, share seam/hanging-node samples; audit heldout probes, orientation, coverage.

### ASL-OPS-09 — Native compression destroys narrow features
- Status: NEGATIVE_CONTROL
- Evidence: 0.4: default Godot 4.7.2 produces 304 triangles area <=1e-12 m² in microfixture; selective force_disable_mesh_compression=true yields zero with unchanged OBJ.
- Limits: Specific fixture, storage/RAM cost unmeasured.
- Reuse: Audit decoded buffers; justify smallest precision exception, never lower area gate.

### ASL-OPS-10 — Cross-patch director transport
- Status: SCOPED
- Evidence: 0.5: direct normal displacement fails 4/4 C2 seams; quintic collar director passes 4/4; second derivative gap <=4.13e-15, deviation from normal <=2.60 degrees.
- Limits: Directed chain, matching transverse chart, regular base/nonzero director; parametric width.
- Reuse: C2 base does not imply C2 normal. Use compatible seam director and verify interior and mesh.

### ASL-OPS-11 — Real curved trim and shell
- Status: SCOPED
- Evidence: 0.6: two single-patch elliptical through-openings with 2 mm offset, closed genus-one meshes, ray probes; refined 50960 triangles each, position <=0.204 mm, wall <=0.240 mm, angle <=2.83 degrees; coarse fails.
- Limits: Single interior ellipse/radial grid; paired offset not minimum thickness or global injectivity.
- Reuse: Choose anatomy-appropriate constrained trim, verify wall/ray/topology, then independent intersection and clearance.

### ASL-OPS-12 — Backend selection by anatomy
- Status: SCOPED
- Evidence: 0.6 planar 400x200x10 mm plate, 80 mm hole: CAD 520 triangles/0.002778% volume error; parametric 16896/0.004959%; implicit 2 mm 82580/0.352128%; 1 mm 330272/0.066499%.
- Limits: Different discretizations; volume/count comparison only, not matched surface error or runtime ranking; implicit benchmark not integrated.
- Reuse: Compare common task-specific gates; CAD for dimensional interfaces where justified.

### ASL-OPS-13 — Static coaxial fit and interference
- Status: SCOPED
- Evidence: 0.6: radius 40 mm hole; 39 mm insert yields 1 mm gap and zero overlap; 40 mm contact rejected; 41 mm overlap 2544.6900494 mm³ agrees with analytic annulus.
- Limits: Static concentric fit only, not motion or general tolerances.
- Reuse: Require positive specified gap and actual intersection test; validate swept envelopes separately.

### ASL-OPS-14 — Unresolved ASL safety and art gates
- Status: OPEN
- Evidence: 0.6 historical 78 distinct Python methods and 12 new native imports, synthetic fixtures.
- Limits: 0.1 migration, opaque critic, global intersection/minimum thickness, multipatch trims, adaptive cache, independent art and industrial references not established.
- Reuse: Resume 0.6.1 with existing gates; DV07, DV05/DV10, DV02-WORLD-T01, DV30-STEINER and DV36; DV26/DV29 open.

## Recovery
Read destination contracts, ARTIST_SKILL and latest registry; restore the matching archive, verify hash, inspect CRITERIA.md and failed candidates, rerun relevant suites in disposable directory. Use calibrated references and independent artistic critique before vehicle work. Exposed fixtures are regression-only. No full car, production promotion or automatic merge. This is external operational memory, not retraining.
