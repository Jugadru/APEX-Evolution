# GE03F — Curvature & Network Repair: operational evidence
2026-12-09. Local experimental checkpoint APEX_Geometric_Evolution_Lab_GE03F_0.3F.zip SHA256 38c191789ef6c019111dfdf128af7cad7a130fcc3dbd5f0cb990d132155a9472, 87383159 bytes, 83 ZIP entries, CRC and 82/82 manifest hashes verified. Archive not hosted here. Recovered 1682 historic manifest entries; 100 old +14 new Python tests; 87 old +28 new Blender geometry checks; all pass. Twelve native CPU Cycles renders, 549944 triangles across new checks including rejected meshes. Prior tests include evidence assertions, not entire historical render/search regeneration. Python 3.13.5, OCP 7.9.3.1, Blender 5.3 RC f78a5e153839. Memory revision retrieved fb5df3813b6ec5b3af5bdab83f779537e0451627. No assets, private observations, binaries or derived images published. No change of model weights.

### GE-OPS-25 — Fixed-boundary corner fairness and feasibility
- Status: NEGATIVE_CONTROL
- Evidence: GE03F: four fixed-boundary methods x six polygon valences. Damped weights legacy 5/6; n6 .00384576, n7 .00497933, n8 .00669630 vs .00631529/.02429423/.04668902. Expanded 101-direction audit: prescribed edge deltas .00507539/.00701039/.00936502 > .005.
- Scope/counterexample: Exposed synthetic fixtures; damping scale developed on these cases. Exact preservation of the prescribed edge curvatures conflicts with the expanded criterion on the tested cross-section. Not a universal symbolic impossibility theorem; n8 legacy remains failed.
- Reuse: Audit prescribed jets before optimizing interior; separate original probes and dense including edges. Do not alter boundary or tolerances silently. GE03F corner_f.py, probe_corner.py.

### GE-OPS-26 — Quadratic-split biquintic Gregory-type patch
- Status: SCOPED
- Evidence: GE03F: 3/3 compatible degree-5 split patches match independent side two-jets; max G2 8.45e-15, FD 4.16e-6, corner probe max .003487; 3/3 incompatible mixed pairs rejected, ordinary unsplit G2 up to .369432.
- Scope/counterexample: Original rational construction, not canonical Hermann arbitrary network. Graph chart, compatible data by construction. 48 effective scalar controls vs 36 ordinary; not equal-complexity ranking.
- Reuse: Use w=a²/(a²+b²); force split pair agreement at local (1,1), all remaining nonzero corner terms vanish to order >=3. Audit regularity and independent boundaries. GE03F gregory_f.py.

### GE-OPS-27 — Interval tessellation at a rational corner singularity
- Status: SCOPED
- Evidence: GE03F: 3 meshes, 62500 triangles, maximum combined error .000980161725865067 <= .001 including outward rounding and float32 quantization; native readback 3/3. Exact Hessian bounds for base, interval cells and local singular factor bound.
- Scope/counterexample: Only the compatible split rational graph class with ideal uniform parameter lattice; no general polygonal transfinite mesh, normal or CAD kernel certification.
- Reuse: Factor vanishing orders; bound w' and w'' by 2/r and 10/r², r=max(a,b), and use outward interval jets elsewhere. Include quantization and cost. Preserve initial reverse-division adapter failure. GE03F rational_cert_f.py.

### GE-OPS-28 — Independent biquintic CAD filling from native boundary jets
- Status: SCOPED
- Evidence: GE03F: 3/3 rectangular 5-face sewn B-reps; 4 shared and 12 free edges; G2 <=2.92e-13 at 101 stations/edge. Native D2 scaled to physical chart, fit rank36; incompatible fixtures rejected. Position-only rank20, G2 up to 1.0153.
- Scope/counterexample: Four exterior polynomial surfaces compatible by construction, known graph charts. No arbitrary 3–8 sided solver or repaired native G2 filling API. Position-only baseline receives less jet information.
- Reuse: Recover and scale native D2 observations; solve coefficients, test compatibility, audit native sewn topology and world curvature independently. GE03F cad_f.py.

### GE-OPS-29 — Finite guided rings versus global Hermite interpolation
- Status: SCOPED
- Evidence: GE03F: 2 cases, 2 methods, same 24 independent scalar data/DOF; all 4 numeric and mesh checks pass, ring G2 <=1.04e-14. Global degree11 RMSE 1.55e-6/1.84e-6 vs rings 3.13e-4/4.01e-4, global power basis condition 1.34e10.
- Scope/counterexample: Finite circular graph rings in squared radius, not canonical guided subdivision or generic extraordinary topology; sampled mesh audit only.
- Reuse: Match radial two-jets and keep regular cap; compare global high-order interpolation before selecting rings, monitor conditioning and local behavior. GE03F rings_f.py.

### GE-OPS-30 — Shared injective rational chart root isolation
- Status: SCOPED
- Evidence: GE03F: prior near case separated, vertical gap lower 1/2000000, contraction <=5/16. Three simple-root intervals <=1e-8, 157 pairs, exact oracle coverage 3/3 and native OCCT three lines. Tangent double root INCONCLUSIVE, native reports only other simple line.
- Scope/counterexample: Common positive-weight homogeneous XY net and independently proved injective chart. Numerator independent of v in crossing fixture; no arbitrary 4-parameter solver, no Euclidean clearance certificate.
- Reuse: Check shared chart/injectivity, sign bounds on vertical difference, Bernstein subdivision + strict derivative monotonicity and exact bracket; preserve unresolved double roots. GE03F isolate_f.py.

### GE-OPS-31 — Equal-control reflection refinement with train-only selection
- Status: PRELIMINARY
- Evidence: GE03F: 36 B-spline coefficients both methods, 289 training observations/region, 28 CV combinations and 4000 fresh reserved observations across two known digital sources. Reflection BMW .257521/.248070→.251509/.239827, Spectral .200140/.198729→.182646/.179012; position RMSE increases within added 10% cap. 2/2 beneficial by fixed criterion, old gates pass.
- Scope/counterexample: Known lateral digital charts, face normals and reprojected source, fresh points not blind new vehicle. Native render still loses BMW highlights; no independent art/industrial fidelity. Different training objectives with same observations.
- Reuse: Scale normal-slope supervision by chart size and n_z, select regularization with train-only folds; freeze coefficients before fresh sample extraction. Retain geometry/reflection trade-offs, not generic smoothing. GE03F reflection_f.py.

## Reproduction
Restore original local ZIP, verify hash/manifest, read README and protocol. python restore_f.py /tmp/ge03f_history; set GE03E_PATH/GE03D_PATH and GE02_ZIP according to output. Historical Python per GE03E README; execute corner_f.py, gregory_f.py, rational_cert_f.py, cad_f.py, rings_f.py, isolate_f.py, reflection_f.py, test_ge03f.py; verified supplied Blender binary for native_history_f.py and native_f.py. Fresh samples require authorized original reference files and reference_fresh_f.py; frozen fit SHA256 2ba0403e43e0be181957af7dc81e5d28ed750f7114ba321e4e511354c7732049. Limits preserved G0 1e-6, G1 .05°, G2 .005, mesh .001, max 150000 triangles, RMSE .055, max .14, normal mean 16°, normalized units. No new evolutionary search, earlier engines preserved. All exposed fixtures are regressions, not blind references. No canonical Gregory/general G2 network, general intersection, or Class-A approval. GE04/full vehicle blocked; DV26/DV29 open. Local archive carries licenses and derivative notices.
