# GE03G — Boundary Feasibility & Artistic Reconstruction: operational evidence
2026-12-09. Local experimental archive APEX_Geometric_Evolution_Lab_GE03G_0.3G.zip, SHA256 2629156e20035213e731dfcc9c6c76c7ba79f15fc2dd0c70fa43295753c5c13d, 100853838 bytes, 134 entries, 133/133 manifest and CRC verified. Not hosted here. 1764 historic manifest entries checked; 114 old+18 new Python, 115 old+18 new Blender geometry checks passed; 420864 triangles in 18 new meshes incl. rejected controls, six CPU Cycles renders, 4000 fresh native reference rays. Historical tests do not regenerate all searches or renders. Python 3.13.5, SymPy 1.14.0, OCP 7.9.3.1, Blender 5.3 RC f78a5e153839. Memory revision retrieved a767ad39dd354be1e6c08315e98c7b4752c17502. No asset, reference observation, binary or derivative image published. No model weights changed.

### GE-OPS-32 — Landmark-preserving boundary redesign
- Status: SCOPED
- Evidence: GE03G: multiplier 1-(1-s)(2t-1)^4, single scalar per network, 21 grid values. n6/7/8 original dense FAIL; redesigned 3/3 sampled G2 corner gates pass at .00482210/.00491070/.00469016. Endpoint and midpoint two-jets unchanged to 4.5e-15; additional 257 and 401 direction probes pass.
- Scope/counterexample: Exposed convex polygon graph fixtures, not independent shapes; modifies prescribed boundary between landmarks. Not global rational tessellation certificate, not general immutable-boundary repair.
- Reuse: Use vanishing endpoint factors and multiplier with zero first/second derivatives at midpoint; optimize bounded changes, separately verify original and dense corner, seam and mesh gates. boundary_g.py.

### GE-OPS-33 — Bounded ribbon extension and interior drift
- Status: NEGATIVE_CONTROL
- Evidence: GE03G: polynomial p6 n8 FAIL .043263 curvature and .004512 sampled mesh. p4 passes corners but n8 interior drift .131154. Posthoc bounded factor 1-(1-s)*2y/(1+y), y=(2t-1)^4, reduces n8 drift to .014933, still FAIL added .01 gate; n6/n7 pass. All 3 bounded pass old sampled corner/seam/tess gates.
- Scope/counterexample: Interior bound measured on stored lattice; not global guarantee. Bounded multiplier selected by existing boundary criteria before additional interior audit; not exhaustive feasibility optimization. Extra boundary shifts .000104452/.000667501/.001140117.
- Reuse: Beware side extension t outside [0,1]; bounded multipliers reduce high-degree extrapolation. Audit interior drift and actual reflections separately. Keep n8 blocked, original/p6 controls. bounded_g.py.

### GE-OPS-34 — Exact multiplicity isolation in shared rational chart
- Status: SCOPED
- Evidence: GE03G: recover historical tangent u=2/7 double and 4/5 simple exactly; native OCCT only one curve. Five nontrivial cases, 12 distinct roots including endpoint, nearby and irrational double roots; rational interval width <=1e-8 and exact square-free/Sturm counts; coincident and zero-root controls.
- Scope/counterexample: Only univariate rational numerator in shared proven injective chart. Irrational control polynomial only, no arbitrary multivariate contact, clearance or native tangency completeness.
- Reuse: Square-free factorization over QQ then exact isolation and independent Sturm count, preserve multiplicity; distinguish even touch from odd crossing, explicitly report coincidence and unresolved general cases. roots_g.py.

### GE-OPS-35 — Equal-mode character guidance on protected Gregory/CAD bases
- Status: SCOPED
- Evidence: GE03G: equal six interior modes; 289 train, two 1000-point reserved splits, 32 searches, 2304 evaluations, 303 rejects, 956 Pareto pass numeric reserves. Direct guide RMSE .00012599/.00012706 vs tensor .00180417/.00173094; none of 32 searches beats direct fit on train position. Native CAD polynomial valid, error 6.37e-15.
- Scope/counterexample: Known analytic ridge family, fixed base, not evolution of arbitrary split controls/topology or blind creative discovery; Pareto numerical validation not full mesh certification. Analytic guide not exact CAD conversion.
- Reuse: Use compact-to-boundary u^3(1-u)^3 v^3(1-v)^3 envelope, compare same independent modes and observations, direct fit/random baselines; audit jets and separately materialize native meshes. evolve_g.py.

### GE-OPS-36 — Nested guide-ring sampling tradeoff
- Status: SCOPED
- Evidence: GE03G: 20 comparisons, 2 cases, 5 levels, equal independent jet observations. Level6 48 values each; nested pole curvature errors 3.50e-10/2.39e-10 vs uniform 1.87e-6/5.38e-5, global RMSE .00032587/.00149893 vs uniform 1.96e-7/1.18e-6. All numeric position/normal/seam gates pass.
- Scope/counterexample: Finite concentric interpolation on smooth graph in squared radius, not canonical guided subdivision or arbitrary extraordinary topology. No new native ring mesh or continuous certificate.
- Reuse: Nested sampling prioritizes pole but leaves outer interval approximation; balance local/global error, retain equal data budget. rings_g.py.

### GE-OPS-37 — Character guide digital transfer with negative control
- Status: PRELIMINARY
- Evidence: GE03G: 289 training samples/region, 4000 fresh native rays after frozen fit. 30 tensor+6 guide linear coefficients vs 36 B-spline, rank36; 4/4 pass legacy numeric/sampled tess gates. Spectral reflection .197263/.194509→.181467/.182758 and lower RMSE; BMW mixed reflection .266999/.283939→.265690/.284562 and worse position.
- Scope/counterexample: Guide adds 3 data-derived coefficients so not strictly equal effective complexity. Same digital charts, not blind vehicle or physically calibrated reference; new digital candidate meshes evaluated in Python, not native imported/rendered. No independent art approval.
- Reuse: Infer guide from train-only normal changes, freeze before new source rays, preserve BMW negative and compare geometry/reflection separately; never promote solely from favorable metric. digital_g.py.

## Recovery
Use authorized local ZIP, verify SHA and manifest. Read README, protocol and requirements; restore_g.py recovers verbatim F and historical archives; source env.sh with matching local paths. Run historical_regress.sh, then boundary_g.py, bounded_g.py, roots_g.py, evolve_g.py, rings_g.py, native_g.py and native_bounded.py with verified Blender, test_ge03g.py. For digital_g.py freeze before fresh source samples using reference_fresh_g.py; requires licensed local source files with matching hashes. Keep original and failed candidates. No changes to legacy G0 1e-6, G1 .05°, G2 .005, tessellation .001, max150000 triangles, heldout RMSE .055/max .14/mean normal16°. New boundary motion limit .01 and posthoc sampled interior limit .01, not substituted for legacy criteria. n8 interior remains blocked; continuous rational network certificate, arbitrary multivariate tangency, canonical Gregory and guided subdivision, independent industrial/artistic review DV26/DV29 open. GE04, whole vehicle and production blocked. Research not weight retraining.
