# GE03J — Multiscale Sculptural Intelligence: operational evidence
2026-12-10. Experimental local archive APEX_Geometric_Evolution_Lab_GE03J_0.3J.zip, SHA256 99911d04b023a12f1f26a5350d4cb3d31c349c3b6bd39de8520f575429b55009, 143713379 bytes, 104 ZIP entries, 103/103 manifest and CRC verified. Archive not hosted here. Parent I nested verbatim. 2112 historic manifest entries; 163 old+14 new Python and 174 old+14 new Blender geometry checks pass; 666176 new native triangles, 10 CPU Cycles renders, 6000 fresh native reserve rays. Historical tests do not regenerate all prior searches/renders. Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0, scikit-image .26.0, cadquery-ocp 7.9.3.1.1, Blender 5.3 RC f78a5e153839. Memory recovered af1e995c5f629239c3020f26e2b6ea41657c4b8f. No private assets, observations, derivative data/images, binaries or model weights published/changed.

### GE-OPS-51 — Signed multiscale curvature with robust background separation
- Status: SCOPED
- Evidence: GE03J: same 1089 heights, robust bilinear IRLS background plus signed prominence and local multiscale principal-curvature maxima. Recovers old weak valley (258 points) and crest (256), both 100% within .04. Prior balanced/single/flat controls pass. Frozen new fixtures 2/3 both signs pass; curved background .497925/.540909 fractions FAIL.
- Scope/counterexample: Initial Gaussian background created side-lobe false positives. Revised detector tuned after exposed cases, cross crest .875887<.9; Y skeleton 7 ends/15 branch pixels, not correct semantic topology. Distance precision not coverage. Not arbitrary graph or industrial semantics.
- Reuse: Use robust background separation only where supported, compare prior detector, test different curvature backgrounds and sign/scale imbalance; preserve failures, abstain on ambiguous topology. semantic_j.py, reserved_j.py.

### GE-OPS-52 — Eight-station disagreement acquisition and invisible detail
- Status: SCOPED
- Evidence: GE03J: four profiles x four schedules, each 8 stations/48 scalar values; 16/16 sampled numeric, G2 and mesh gates. Historical mean held RMSE uniform .00187688 vs disagreement .00166538; new weak .00078420 vs .00024743; new double frozen schedule .00157047 beats disagreement .00190242. Exact invisible compact bump on [1/16,3/16], peak 1/100, equal queried two-jets; minimax error >=1/200 at peak.
- Scope/counterexample: Quintic/cubic disagreement not calibrated uncertainty, finite radial rings not canonical guided subdivision. Adversarial bump constructed after schedule; proves ambiguity within constructed family, not a blind recovery trial. Visually concentrated rings persist.
- Reuse: Count all observations, compare equal budgets, distinguish approximation of true profile from tessellation, include compatible unseen-shape controls. rings_j.py.

### GE-OPS-53 — Corner blow-up factorization of historical singular polygon
- Status: SCOPED
- Evidence: GE03J: for H ideal compact octagon, factor r^3 at each vertex, bound A(r,t) and jets in regularized chart, transform Hessian to XY. Exact partition area/center checks. rho1/4 corner bound 16217.062966; regular 16384 cells max 59833.045540, no unresolved denominators; first global bound ~1.6482e10. Historical evaluator 5000 sample max abs-sum 16.923508.
- Scope/counterexample: Ideal exact stored vertices/coefficients and rederived side distances only, IEEE outward assumptions, not independent formal proof. 15811/16384 regular local interpolation upper bounds >.001, worst 2.380857. No certified mesh under 150000 cap, no end-to-end rounding or general rational curvature certificate.
- Reuse: Factor radial vanishing orders before differentiation; cover corners with nonsingular scaled weights, regular area with ratios. Separate finite conservative Hessian from feasible tessellation and native quantization. singular_j.py, singular_audit_j.py.

### GE-OPS-54 — Exact critical sections for nonlinear bivariate factors
- Status: SCOPED
- Evidence: GE03J: rational factor degree<=2 in v, leading coefficient, boundary and discriminant events; exact slab root counts and rational event sections. Ellipse 0/2/0, cusp, double parabola multiplicity2; OCCT curves 1/1/0. Separated and coincident distinguished; irrational event sections and cubic v INCONCLUSIVE.
- Scope/counterexample: Shared identity XY graph only. Critical sections are not general component gluing or arbitrary four-parameter SSI; section root vs factor multiplicity distinct. Native zero curves not proof of no contact.
- Reuse: Use exact event isolation and Sturm count, retain unresolved algebraic events; distinguish contact components from native curves. contact_j.py.

### GE-OPS-55 — Equal-budget two-level local spline and directional acquisition
- Status: PRELIMINARY
- Evidence: GE03J: 545 common initial +256 new observations per schedule, same 801 train each; 36 global vs 25 coarse+11 fine selected functions rank36. 12 CV options per family, 4000 fresh rays after freeze. 8/8 legacy sampled numeric passes. Spectral uniform local reflection .187094/.183935 vs global .210521/.206291; BMW gains small. Adaptive schedule not consistently better.
- Scope/counterexample: Same known digital charts, not new vehicles, selected fine supports via all initial train before CV, not nested CV. Additive hierarchical enrichment not canonical THB or calibrated UQ. Generic local BMW highlight still missing.
- Reuse: Select compact fine functions and measure actual acquisition cost; compare same linear rank, fixed held rays and visible shape. Preserve acquisition and BMW counterexamples. digital_j.py, reference_j.py.

### GE-OPS-56 — Narrow curved Gaussian guide recovers BMW highlight with position trade-off
- Status: PRELIMINARY
- Evidence: GE03J: 25 coarse +7 signed/asymmetric Gaussian linear controls +4 line params (36 DOF), 801 same adaptive train, 18 bounded variable-projection starts, freeze then 2000 fresh native rays. BMW line width .014015 in chart v, native highlight recovered visually; reflection .181099/.169414 vs global .214088/.239019. Position .00195243/.00193358 vs .00089902/.00095270, exceeds F extra 10% deterioration guard; legacy numeric/tess pass .000415189.
- Scope/counterexample: Gaussian decays but not exact compact support. Different search cost; same known chart and faceted reference proxy; same-author visual critique not independent approval. Normal tail worsens, broad reflection differs. No general recovered identity or Class-A.
- Reuse: Use train-only variable projection with signed profile and path hypotheses, freeze before new rays; compare matched DOF and preserve position/reflection trade-off. Do not promote on visible highlight alone. narrow_j.py, reference_narrow_j.py.

## Recovery
Use authorized local original ZIP, verify SHA256 and manifest, read README and protocol. restore_j.py, env.sh recover I and ancestors; historical suites rerun in copies. Run semantic_initial_j.py and singular_first_j.py in separate output paths (preserve initial negatives), semantic_j.py, reserved_j.py, rings_j.py, singular_j.py, singular_audit_j.py, contact_j.py. Digital plan/train native rays, fit before fresh; freeze SHA256 d150ace6a8d21e2b86cbbeb06313819aaea85ca9126c7fb7bab8018cfe61bea2; narrow fit then fresh seeds 912801/912873, freeze d6a6a683b6c057466a4e28c42b9a6dfd9c107a593d177ff71c31f907ad3ba06a; native_j.py, native_narrow_j.py, test_ge03j.py. All old numeric gates unchanged G0 1e-6, G1 .05°, G2 .005, tess .001, max150000 triangles, reserved RMSE .055/max .14/mean normal16°, drift .01; retain F extra positional tradeoff 10% as FAIL for BMW narrow. No new structural evolutionary runs; old ledgers intact. Curved background, crossing/bifurcation, hidden-detail universal acquisition, singular continuous tessellation, general SSI, canonical guided subdivision, independent industrial/artistic review DV26/DV29 and Class-A open. GE04/full vehicle/production blocked. No merge or training of weights.
