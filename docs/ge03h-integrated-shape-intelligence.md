# GE03H — Integrated Shape Intelligence: operational evidence
2026-12-09. Local experimental archive APEX_Geometric_Evolution_Lab_GE03H_0.3H.zip, SHA256 1e92e2602c83b331e8422ad42a8455ba7f73cda5e43a85620a95773d55ae1208, 117124844 bytes, CRC and 125/125 manifest hashes checked. Not hosted here. 1897 historical manifest entries verified; 132 old+16 new Python tests, 133 old+27 new Blender geometry checks all pass; 550080 triangles incl. rejected controls, 14 CPU Cycles renders, 4000 fresh native reference rays. History is evidence/test rerun, not regeneration of all prior searches/renders. Python 3.13.5, OCP 7.9.3.1, Blender 5.3 RC f78a5e153839, memory revision 6122bec6fe289f2d1d6119c87a1f0066807e350f. No private assets, reference coordinates, derivative geometry/images, binaries or weights published/changed.

### GE-OPS-38 — Localized two-jet-preserving octagon fairing
- Status: SCOPED
- Evidence: GE03H: F=B+T(O-B), T product of clamped quintic or rational distance factors with zero two-jets at edge. 14 width evaluations; compact w=.2 drift .007028723, rational .1 .007855787; compact .075 .001136123 sampled and .001131821 fresh 5000 probes, G2 1.093e-12, corner .004686416, tess reserve .000047763. All pass existing .01/.005/.001 gates.
- Scope/counterexample: Exposed octagon graph, same G redesigned boundary s=.5, staged discrete width selection not global free boundary optimization. Original visual ripples persist; no global curvature/tessellation certificate.
- Reuse: Keep original and bounded negative; localize changes with two-jet-zero product, audit dense seam, corner, interior and actual mesh. fair_h.py, cert_width_h.py.

### GE-OPS-39 — Continuous ideal polygon vertical drift bound
- Status: SCOPED
- Evidence: GE03H: width .2 inconclusive 106132 cells, 61099 unresolved. Width .075: 1144 cells, zero unresolved, max accepted outward bound .009979336114878435 <= .01. Convexity/origin proved via exact rational vertices, use nearest-side weight ratios at singular corners.
- Scope/counterexample: Ideal chart from exact stored polygon vertices and ribbon coeffs, normalized distances rederived; not end-to-end float error, curvature or tessellation proof. IEEE arithmetic assumptions, no general rational network claim.
- Reuse: Bound normalized blend weights by min(1,ratio to nearest side), bound each ribbon and compact mask with outward intervals; refine cells, unresolved stays inconclusive. cert_drift_h.py.

### GE-OPS-40 — Exact bivariate isolated tangency and closed ellipse
- Status: SCOPED
- Evidence: GE03H: complete square for positive-definite rational quadratic difference on shared identity XY chart. 3/3 scoped results: separation min 1e-6; isolated point (3/7,5/11); transverse ellipse min -1/40 with exact projection radii² 3/230,1/115. OCCT reports 0/0/1 lines. Boundary crossing and saddle inconclusive.
- Scope/counterexample: Only strictly positive definite quadratic height difference with center inside domain and ellipse wholly inside. Zero native lines cannot rule out isolated contact, not full arbitrary SSI or distance certificate.
- Reuse: Check common injective chart; exact SPD, minimum and projected extent; separate isolated point vs curve, preserve unresolved cases. contact_h.py.

### GE-OPS-41 — Directional character-line extraction and abstention
- Status: SCOPED
- Evidence: GE03H: 289 height observations each, 5 new same-session analytic fixtures, columnwise transverse curvature proxy and DP coherent path both 5/5 classification/localization; three single-crest RMSE .012436/.004524/.009651, reject ambiguous double and flat.
- Scope/counterexample: Known orientation and small related synthetic family, not true invariant principal-curvature ridge detector, same-session reserves not independent blind benchmark. Both methods same results, no DP advantage established.
- Reuse: Use transverse second-difference score, explicit strength/ambiguity abstention; don't invent single guide on multi-crest; verify line localization on known control. character_h.py.

### GE-OPS-42 — Structural evolution with equal continuous DOF
- Status: SCOPED
- Evidence: GE03H: tensor 12 vs guide 9+3 continuous parameters, 18 searches x72=1296 candidates, 77 explicit architecture switches, no gate rejects. Both structural NSGA-II and random pick guide in all 6 searches each. Only one NSGA-II run marginally improves direct fit. New oblique held RMSE .009553/.009446 vs guide .001481/.001552.
- Scope/counterexample: Separate categorical gene and family-specific direct seeds; not pure equal-optimizer ranking or arbitrary topology/production. No new structural resume test, old engines preserved. Standalone graph fixtures not G2 network evolution.
- Reuse: Compare direct fit and random control, record family changes/genealogy/DOF, reserve unseen observations; don't credit evolution for initialization gains. character_h.py.

### GE-OPS-43 — Adaptive finite rings and hidden-band counterexample
- Status: NEGATIVE_CONTROL
- Evidence: GE03H: 3 profiles x 3 methods, 8 stations x6 scalar values each; adaptive pole profile global RMSE 2.055e-6 vs uniform 2.545e-4, nested 5.308e-6. 8/9 old numeric/sampled mesh pass. Hidden-band adaptive tess .00138567 > .001, concentrated reflective ring.
- Scope/counterexample: Endpoint-roughness selection misses narrow features; finite rings not canonical guided subdivision, no continuous mesh proof. All 9 native imports pass incl. rejected candidate.
- Reuse: Count actual acquired data; balance forced pole and outer intervals, preserve hidden-detail/tess failure, use more discriminating acquisition not relaxed gates. rings_h.py.

### GE-OPS-44 — Nonoverlapping digital chart transfer and visible negative
- Status: PRELIMINARY
- Evidence: GE03H: two new isolated side rectangles, 289 train observations each, 4000 native reserved rays after freeze, 12 continuous DOF each. All 4 numeric sampled gates pass; BMW detector abstains, forcing guide worsens both reflection RMSE .292495/.318462→.303199/.329726. Spectral accepts, .334730/.329372→.275247/.272202. 6 native checks and 6 renders.
- Scope/counterexample: Same licensed digital sources, different nonoverlapping E-side rectangles not blind new vehicle or metrology. BMW original narrow highlight still absent; guide cannot recover all intent. First probe grid failure, first fit import failure and prefreeze rays quarantined.
- Reuse: Freeze fitted coefficients before new ray extraction, retain abstention and forced-guide control, evaluate equal DOF and actual normals/reflections; independent art remains open. digital_h.py, reference_h.py.

## Recovery
Recover authorized original local archive by SHA256 and manifest; read README, protocols, requirements. Use restore_h.py, env.sh, historical test/native scripts from G and F. Run fair_h.py, cert_width_h.py, cert_drift_h.py .2 (preserve inconclusive), cert_drift_h.py .075, contact_h.py, character_h.py, rings_h.py, digital_h.py with authorized native reference_h.py and reference_fresh_h.py, native_h.py/native_digital_h.py, test_ge03h.py. Frozen digital SHA256 dfbe235d363dbe64f21c740a19dacc36565f2f3ce7026eabcc26f9c8e1bb4278. All legacy gates preserved: G0 1e-6, G1 .05°, G2 .005, tess .001, 150000 triangles, held RMSE .055/max .14/mean normal 16°, boundary and interior drift .01. Preserve prefreeze quarantine and initial failures. General continuous rational tessellation and curvature, arbitrary multivariate SSI, canonical guided subdivision and independent industrial/artistic review DV26/DV29 remain open. GE04/full vehicle/production blocked, no merge or weight training.
