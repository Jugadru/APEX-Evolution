# ASL 0.6.1-B — Advanced Trimming & Geometric Safety

2026-12-09. Memory recovered before modeling from PR #4 commit aef1c6549f6a5415a72ee87c4f4446ccdd933cb8. Relevant DV07, DV05/DV10, DV02-WORLD-T01, DV-SEAM-COVER-T01, GE-OPS-07/10, SM12-05, ASL-061A. Registry base d0cfc2c755ebd3ea755fdb2aa3fa0c67fd92b123. Research only, no production assets or weight changes.

Baseline ZIP 0.6.1-A 21e4d64eb362e1e65ceb1c0c83bf72ef79638131a95e73c12124db58c3c235eb, nested 0.6 ZIP e646d7f97e8ef6932ac86ace38e9bd2721b7ba82e51d5609f84533574751d62c. 48+174 manifest entries verified, 87/87 previous Python tests rerun, 13/13 new (3 affected methods rerun after final duplicate guard). Blender 5.3 RC f78a5e153839 and Godot 4.7.2 ed1daf0bf, 4/4 imports each, no degenerates at 1e-12 m²; default compression. Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, Shapely 2.1.2 GEOS 3.13.1, Trimesh 4.11.1.

## ASL-061B-CDT — Polygonal multi-patch constrained trimming
Status: SCOPED.
Evidence: Four synthetic original surface-family fixtures; one concave cutout or two holes crossing front/blend/rear interfaces. Per-cell GEOS CDT, shared UV IDs, boundary and seam coverage. Four 64-grid models pass 0.5 mm/8 degree gates; 14416/45728 triangles, walls <=0.350 mm, seam gap <=1.111e-16 m and C2 jet gap <=4.127e-15. Ray and topology gates pass.
Limits: Polygonal chart intent, uniform grid, directed chains only, UV coordinates rounded to 13 decimals and audited. No arbitrary curved trim, local adaptation, physical CAD or art approval.
Reuse: Clip per semantic patch and grid, use constrained triangulation and shared seam IDs; check bidirectional coverage, incidence and no artificial seam walls. Test arbitrary cases and native geometry separately.

## ASL-061B-GRID-FAIL — Coarse constrained triangulation still misses surface precision
Status: NEGATIVE_CONTROL.
Evidence: Eight 16/32-grid candidates all fail position <=0.5 mm despite correct topology and openings; 64-grid 4/4 pass. Coarse position errors 1.116–5.671 mm.
Limits: Synthetic polygon cuts, unequal density; not direct performance comparison with 0.6.1-A elliptical single-patch meshes.
Reuse: Preserve rejected resolutions; use interior and wall error probes, not topological validity alone; investigate localized refinement with identical gates.

## ASL-061B-EXACT — Exact stored-triangle improper contact classification
Status: SCOPED.
Evidence: All 1228965 AABB candidates (722056 incident) checked with exact dyadic integers and homogeneous rational intersections; 4/4 stored binary64 meshes have zero improper contacts. 11 controls, random coplanar oracle comparison against GEOS, 3 affected tests rerun after duplicate-face guard.
Limits: Exact arithmetic on encoded vertices, not analytic surface or decoded engine geometry; not independently formally verified; arbitrary 3D oracle coverage limited; no containment of separate solids.
Reuse: Sweep exact-coordinate AABBs; classify legal common indexed simplex vs extra intersection using both directions including coplanar cases. Reject duplicate indexed face before legal-contact shortcut. Repeat on actual target geometry.

## ASL-061B-THICKNESS — Rational lower bound for opposing triangle layers
Status: SCOPED.
Evidence: Paired normal offset 2 mm; exact squared vertex-face and edge-edge distance tests plus outward-rounded AABB pruning verify >=1.9 mm between stored opposing triangle layers, all 4 models, 858878 candidates, 6 controls.
Limits: Requires disjoint nondegenerate triangle layers; conservative threshold, not exact minimum, wall thickness, post-import or continuous surface bound; exploratory not a new nominal acceptance gate.
Reuse: Use rational thresholds, conservative broad phase and exact feature comparisons; include parallel, skew and endpoint cases. Separate stored-mesh proof from analytic and native precision.

## Protocol and proof scope
Frozen sampled limits 0.5 mm surface/walls, 8 degree normal, 2 mm paired normal offset <=1e-12 m, sampled offset margin <.8 and Jacobian >1e-8, UV union coverage/overlap <1e-12, topology/rays, <50960 triangles per fixture; no relaxation. Four synthetic polygonal-domain fixtures; 16/32/64 grids, no local adaptation in this increment. C2 continuity of original directed chart maintained. AABB exact ordering and dyadic integer arithmetic classify contact between stored triangles by plane cuts, contained vertices and coplanar segment crossings, legal indexed simplex allowed; reject duplicate face. Exact rational threshold distance for disjoint triangle layers is determined by vertex-face or edge-edge features, including boundary minima; outward rounding conservatively includes potential pairs. Tests are not formal verification or a continuous-surface certificate. New lower-bound experiment is not an acceptance gate replacing nominal thickness. All negative candidates retained.

## Local evidence and reconstruction
APEX_Shape_Language_0.6.1-B_Advanced_Trimming.zip SHA256 f8da9bffe4798fd44cb506995d77d82235349c86742e53e2ea3028fb5971b680, 51 entries, 50 manifest hashes and CRC PASS. No local assets/code uploaded to public repo; source hashes identify original experiment.
- trim061b.py 45d8a9d81f05061ffa7c18390f3941151247b68eb50ba2bd7f74386629058c4a
- exact061b.py 758226ae275c0d80a91234c49fff5511821d2e8a629e6d2f1a15d119bd518767
- thickness061b.py a110e1a128a154382a23264b736a026873f20d4b086518b4315a0883e3b27cc3
- results.json 42ed3f1870b8a6271ead185c38593e82e5f2a9a24c64b030250ce1999fb12e4e
- exact.json 2d65adbae7a527669c4e175c7033f42bbbbf0373d2198b1253633e20b28ef6a5
- thickness.json d18c1526db23c1449af76e279d7d89e74bc702c34bd38e1d8a8e62a515091e85
- test061b.log 7e17340b78469fabd7b74474d737cceffcef7156440853443244e85df411fe44
- exact_final_tests.log 1b5d0d52b7728d9aad5e05b797bbb33ff14871bf0d8370758352d99125a565bd

Restore archive according to README, bash run_regressions.sh, python trim061b.py, python exact061b.py, python thickness061b.py, python verify061b.py, bash run_native.sh with native binaries and python preview061b.py. Next functional housing 0.6.1-C with explicit physical interfaces; optimize local trimming, curved boundaries and native decoded exact safety remain open. DV26/DV29, 0.1 migration, analytic certification, independent art review, production and 0.7 promotion remain open.
