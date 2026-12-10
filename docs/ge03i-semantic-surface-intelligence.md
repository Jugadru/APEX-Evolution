# GE03I — Semantic Surface Intelligence: operational evidence
2026-12-10. Experimental local checkpoint APEX_Geometric_Evolution_Lab_GE03I_0.3I.zip, SHA256 f0cfa13859bbc1c5dc1e4b36220a31d6c068f6e6218a561ef98f9a5997825837, 128003144 bytes, 91 ZIP entries, 90/90 manifest and CRC verified. Archive not hosted here. Parent 0.3H nested verbatim. 2022 historic manifest entries verified, 148 prior+15 new Python checks, 160 prior+14 new Blender geometry checks pass, 433920 new native triangles, 10 CPU Cycles renders. Historical suite resumed after invocation timeout; not full historical geometry/search/render regeneration. Blender 5.3 RC f78a5e153839, Python 3.13.5, OCP 7.9.3.1, SymPy 1.14.0. Memory recovered 5d57cb551cbf19f4dd4fed2f612c590edf17602b. No assets, derived private reference data, binaries or weights published/changed.

### GE-OPS-45 — Separate hidden-feature acquisition from tessellation repair
- Status: SCOPED
- Evidence: GE03I: same historical 8 stations / 48 scalar values, 36672→118720 triangles; 10 probes/triangle max .001548563→.000486273 (threshold .001, cap150000). Interior-score schedule refined .000328291. Two cases incl. shifted band; 10/12 sampled configurations pass. Native two historical meshes pass.
- Scope/counterexample: Historical schedule reused, not new adaptive acquisition; no continuous tess bound or global shape recovery. Identical underlying reconstruction after refinement; reflective rings persist. Shifted band fresh same-family case, not blind benchmark.
- Reuse: Distinguish fit error and mesh error, keep same acquired data for refinement, audit centroid/edge/interior probes, preserve coarse negatives. rings_i.py.

### GE-OPS-46 — Principal-curvature direction detection and semantic ambiguity
- Status: NEGATIVE_CONTROL
- Evidence: GE03I: fit cubic spline to 1089 graph heights, ambient shape operator restricted to orthonormal tangent frame; directional nonmaximum of signed principal curvature. Initial balanced pair near-center fractions .330/.334 and .350/.347; false opposite-sign detections on single crest/valley. Revised cutoff max(3,.60*global abs principal curvature max) gives 4/4 balanced signed-line detections, 100% selected points within .04 of known centers; flat abstains. Fresh unequal-amplitude pair misses weak valley.
- Scope/counterexample: Threshold tuned on exposed cases, not external validation; proximity of selected points is not full line coverage. Side lobes may be geometrically genuine but not intended features. No arbitrary topology, crossing/bifurcation or general mesh semantic inference.
- Reuse: Compute world-metric curvature rather than chart-axis Hessian alone; distinguish intrinsic curvature extrema from design intent. Preserve weak-feature negative, avoid global threshold as universal. semantic_initial_i.py, semantic_i.py.

### GE-OPS-47 — Two signed guides with equal declared continuous DOF
- Status: SCOPED
- Evidence: GE03I: tensor 16 coefficients vs 12 linear +4 line parameters, 1089 common heights. Revised guide held RMSE 2.4e-5–2.8e-5 vs tensor .00846–.00962 across two paired cases/two 2000-point reserves. 8 initial+8 revised searches, 1152 evaluations, 16 hashed ledgers; revised 47 architecture switches. Both structural NSGA-II and random select guide after revised detection, tensor before. No improvement over direct family seeds.
- Scope/counterexample: Guide width prior fixed .065 from analytic family; same continuous DOF but different representation and prior. No superiority of optimizer, no general topology or G2 network evolution, no interruption/resume test. Synthetic known family, revised on exposed data.
- Reuse: Use competing representation hypotheses, direct baseline and random control; detect lines before fitting; do not credit evolution for seed quality. Keep original failed detector/ledgers. semantic_i.py, semantic_mesh_i.py.

### GE-OPS-48 — Regular rational polygon chart Hessian and stored vertex certificate
- Status: SCOPED
- Evidence: GE03I: two regular rational graph pieces on exact dyadic octagon; shared positive denominator, numerator difference vanishes to order 3 at x=0. Exact seam two-jet equality, sampled G2=0, interval Hessian abs-sum <=1.144977875540594. 10240 triangles, combined bound .00005823999790246805 incl. vertex evaluation and float32 quantization, native coordinate L1 3.4116219571611595e-9 within bound.
- Scope/counterexample: Separate new fixture, NOT historical corner-singular transfinite octagon. Ideal graph and exact dyadic mesh, finite IEEE interval arithmetic; no continuous normal/curvature error or arbitrary CAD certification.
- Reuse: Split domain along compatible seams, bound Hessian over enclosing cells, account for vertex evaluation and actual quantization; never transfer regular denominator proof to singular network. certificate_i.py.

### GE-OPS-49 — Exact bivariate affine-factor contact networks
- Status: SCOPED
- Evidence: GE03I: common identity XY chart, exact rational polynomial difference factorization; two crossing lines, intersection (1/2,1/2), double tangent line multiplicity 2 and simple line. Native OCCT returns 4 curve segments for crossing, 1 curve for double-line case, 0 separated. Exact separated/coincident controls; nonlinear factor INCONCLUSIVE.
- Scope/counterexample: Only rational polynomial difference with all nonconstant factors affine, domain square. Not arbitrary SSI; native curves can split at junctions and miss tangent components. No Euclidean gap certificate.
- Reuse: Factor exactly, clip to domain, preserve multiplicity and junction coordinates; distinguish components vs native segments and unresolved nonlinear factors. certificate_i.py.

### GE-OPS-50 — Reflection-oriented directional spline comparison and BMW negative
- Status: PRELIMINARY
- Evidence: GE03I: same two licensed H digital side charts, 545 train observations each incl. 256 new native rays, 4000 new reserved native rays after freeze. 36 linear uniform vs 32 linear+4 knot locations directional, train-only 4-fold selection, six numeric fits pass. Spectral directional reflection .163244/.163748 vs position uniform .217845/.209884, position worsens. BMW directional .280635/.276015 vs .280650/.275662 (mixed), actual narrow highlight still absent. Five digital diagnostic renders.
- Scope/counterexample: Same known digital regions, new points not new vehicles; directional more hyperparameter trials, equal declared continuous shape DOF not equal search cost. H had 12 parameters and 289 train points, not equal complexity vs I. No art approval, physical reference or recovered BMW line.
- Reuse: Separate normal/reflection and position metrics; freeze before fresh native reference extraction; inspect actual narrow highlight and reject favorable aggregate metric as artistic proof. digital_i.py, reference_i.py.

## Recovery
Use authorized local ZIP, verify SHA256/manifest, read README and protocol. Restore H and its ancestors in isolated directories; source H env.sh, set GE03H_PATH, include GE03G_PATH in PYTHONPATH. Run rings_i.py, semantic_initial_i.py (separate output), semantic_i.py, semantic_mesh_i.py, certificate_i.py, test_ge03i.py and native_i.py with verified Blender. Authorized reference_i.py train, digital_i.py freeze, reference_i.py fresh, digital_i.py evaluate. Frozen fit SHA256 83bd052523f0f914fb98e026e301ebfc6dd3cc16b7dd14c0c3a36370fa170ce1. Preserve all exposed negative controls. Old gates unchanged G0 1e-6, G1 .05°, G2 .005, tess .001, max150000 triangles, reserved RMSE .055/max .14/mean normal16°, interior drift .01. H singular polygon continuous Hessian/tess, weak semantic valley, BMW highlight, general hidden-feature acquisition, general SSI, canonical guided subdivision, DV26/DV29, Class-A and GE04/full vehicle/production remain open or blocked. No merge or model-weight training.
