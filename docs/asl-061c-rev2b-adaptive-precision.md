# ASL 0.6.1-C REV2-B — adaptive and precision-safe tessellation (2026-12-10)

Recovered memory at 47fc319ce5af1c7e84f16058e3f981a4a55c7105 (512 records), registry base 47fc319ce5af1c7e84f16058e3f981a4a55c7105. Original REV2 archive SHA256 86847970e6ac1da9467ff11eaf981b9a70914802f9500e1560b101feb7ffcf41, 81 manifest hashes checked. All 140 historical Python methods rerun (includes report checks), 12 new methods. Separate dense probe experiment. Frozen gates: .5 mm/8 degrees, seat <1e-6 mm², projected gap >=1.5 mm, boundary/seam <1e-6 mm, domain union/overlap <1e-6 mm², vertical thickness, ray and topology, no faces area <=1e-12 m², fewer triangles than previous meshes and fresh default native import. No analytic or external design change. No production or model weights changed.

## ASL-061CR2B-REFINE — Semantic-domain Delaunay with geometry-driven edge insertion
Status: SCOPED.
Evidence: Same REV2 graphs and polygonal boundaries; independent region Delaunay with required edge recovery, shared rounded IDs, midpoint refinement. 6 mm seeds: lens 7352 vs 42496, panel 10316 vs 45164; 4 mm seeds 10992/15508. Total 26514 vs 96506, ~72.53% reduction. 259 additional probes per top face: 2062676 total, max .204346 mm and 7.383935 degrees; original .5mm/8 degree limits maintained. Domain coverage <2e-8 mm² each, actual seat uncovered 3.5953e-8 mm². 140 old +12 new methods, both mesh arrays deterministic on replay, eight CAD parts preserved.
Limits: Two exposed graph fixtures, global retriangulation of each region, not general CDT, incremental cache or continuous error certificate. Same analytic shape and discrete contour, not new artistic sculpture.
Reuse: Preserve semantic boundaries and actual mesh coverage, compare seed densities under common gates, refine failing edges rather than globally densify. Check original and fresh edge/corner probes, topology and native readback.

## ASL-061CR2B-COLLINEAR — Near-collinear candidates can defeat adaptive refinement
Status: NEGATIVE_CONTROL.
Evidence: Initial 6 and 4 mm lens candidates produce nonfinite normals and hit 12-iteration budget. Final candidate rejects UV determinant magnitude <=1e-8 mm² before required-edge recovery; coverage and seam checks rerun, final physical area gate unchanged at 1e-12 m². Both lens candidates recover.
Limits: Filter alone not a topology repair or safe arbitrary triangle deletion. Requires independent domain union, overlap, boundary, incidence and full mesh validation; 10 decimal mm coordinate IDs are fixture-specific.
Reuse: Treat nonfinite normals as failure, preserve original candidate log. Reject or recover numerically degenerate chart candidates; never discard geometry without independent coverage and topology checks.

## ASL-061CR2B-DEFAULT — Default native import recovered through source tessellation
Status: SCOPED.
Evidence: Fresh default OBJ import with no compression override: Godot 4.7.2 10/10 zero degenerates, vs previous lens 19/body 18. Blender 5.3 RC 10/10. Selected source min triangle areas lens 3.7706243e-7 m², body 1.7573218e-8 m². Exact stored contact audit 54017+86890 pairs, zero improper contacts. 28 STEP CAD pair checks pass.
Limits: Only selected synthetic meshes and default OBJ import configuration; no decoded exact triangle contact, continuous analytic clearance, memory/VRAM benchmark or production asset approval.
Reuse: Avoid clipping tiny boundary fragments with unrelated grid; measure actual native buffers, preserve failed baseline, require default settings when applicable; do not equate count and degeneracy tests with full native fidelity.

## ASL-061CR2B-ART — Density optimization does not establish reflective fairness
Status: PRELIMINARY.
Evidence: Five actual Blender Workbench diagnostics. Despite passing numeric and default native import gates, coarse flat-face zebra is visibly serrated, assembled lens shows rim shading artifacts; silhouette, rectangular panel and opaque lens unchanged.
Limits: Same-author visual critique, no measured reflection equivalence or independent art assessment. No projector, general assembly DSL, full 0.6.1 or 0.7 promotion.
Reuse: Evaluate reflection and shape fairness separately from tessellation efficiency. Compare analytic versus face-normal diagnostics and smooth normals with protected interfaces; do not promote based on polygon count.

## Local evidence and reproduction
Archive APEX_Shape_Language_0.6.1-C_REV2-B_Adaptive_Precision.zip: 40512442 bytes, 82 entries, CRC and 81 manifest hashes checked. SHA256 77dd7e84929dc5d7c4b6c1f52f01609147d41d3b6e7206614c3ee6a2a014ca98.
- adaptive.py 2a512965be6cf79728e3ca6ffe873727bda3ef44f371f77957df264a60f28f73
- study.json dc8df5773c66d8d1fa4bf7a877ed751276d6735cd76c8934e5eb67c1116fd18f
- dense.json fe18cf0c3f6a393c71870018581525669857aad9942e4b467edd076a17c4e8a6
- verify.log 150ef33e51403d613374a201541cea55372759653fed54790f5657cf6f0849ef
- exact.log 7c2456aba7510a0f163ca635dae6380aba3b9bdc8411be3445cb25f4ecd8baf2
Restore immutable baseline and nested checkpoints using local README. Run historical suites, adaptive_initial.py (lens failure), adaptive.py, select_parts.py, exact_check.py, native driver (default), dense.py, verify.py, render_rev2.py. Blender 5.3 RC f78a5e153839 and Godot 4.7.2 ed1daf0bf. Exact stored mesh audit and sampled analytic approximation are separate; no full native/continuous safety certificate. Repeated geometry arrays for both changed parts, eight CAD filesets byte-identical; no full fresh CAD reconstruction. No local asset/source binaries published. Keep DV26/DV29, surface fairing, optics and general DSL open. No merge or production promotion.
