# ASL 0.6.1-C REV2-C2A — Variational Fairing (2026-12-10)

Memory recovered before modeling at f56fb30565945cd2bf97b5384223e0d7ddc6a885 (611 records); registry base f56fb30565945cd2bf97b5384223e0d7ddc6a885. C1 ZIP SHA256 d6c263502907af364ca2aaa9fef3d4649bd03d648972ba307b319613d2ea9305; 168/168 manifest hashes and all six Blender parts verified. 164 prior methods reexecuted, 11 new (includes report checks). Original C1 geometry retained, 44670 triangles; no new fairing mesh or geometry promotion. No weight training or production.

## ASL-061CR2C2-SUPPORT — Compact quintic spline corrections with protected interfaces
Status: SCOPED.
Evidence: Shared scalar height correction in signed exterior edge distances, product weights, quintic outer-box mask; clamped degree-5 basis drops first/last three functions. Endpoint value and first/second derivatives zero by construction; sampled protected interior and boundary value/gradient <1e-12. Analytic gradient agrees with finite differences, C1 reference energies reproduced on original and shifted grids.
Limits: Known convex inner polygon and graph chart, scalar correction, centered finite-difference Hessians; not arbitrary 3D B-spline surface or continuous optimization certificate. No final corrected geometry selected.
Reuse: Protect crown and physical seats as explicit support constraints, retain zero boundary two-jets; separate reference and updated metric and test actual derivatives.

## ASL-061CR2C2-FAIRING — Five constrained spline families fail dual fairing target
Status: NEGATIVE_CONTROL.
Evidence: SLSQP fixed-metric min-common reduction, sampled cutting-plane displacement/gradient constraints. 6/13/18/27/39 coefficients; 299216 lattice samples per candidate, 1496080 total, both metrics, 4 shifts each of 2 graphs. Worst common reductions 2.597256/6.239513/3.429355/8.159977/7.471180%. Best 27 coefficients, max drift .149917mm, normal drift 1.997017deg, best individual 8.528851%. 0/5 meet 10% dual target. 164 prior +11 new verification methods.
Limits: Restricted basis, conservative sampled gradient constraint, fixed-metric training not joint nonlinear updated metric optimization; finer family trained at 1.5mm vs initial 2mm. Not equal-information comparison across all families or proof of infeasibility; original C1 retained.
Reuse: Use explicit tradeoff between fidelity and fairness, retain failures, verify independent grids and both physical energies. Do not approve from optimizer success or isolated best metric; investigate richer compact support or independently justified design changes.

## ASL-061CR2C2-WINDING — Engine winding convention in native face matching
Status: SCOPED.
Evidence: Initial CCW-only oriented triangle assignment fails both Godot cases; corrected comparator uses only reversed cyclic permutations for documented clockwise Godot, ordinary cyclic for Blender. 4/4 face bijections recovered; synthetic orientation and inconsistent duplicate-position controls pass.
Limits: Known source face correspondence, finite position threshold .05mm, no arbitrary unknown-topology reconstruction. Comparator correction only, not modification to imported meshes.
Reuse: Audit winding convention before comparing engines; require consistent source identity and exact same decoded coordinates across corner copies, no arbitrary face flips or tolerance welding.

## ASL-061CR2C2-DECODED — Exact static contact audit on actual decoded binary32 meshes
Status: SCOPED.
Evidence: 20 fresh default native OBJ imports on unchanged C1. 4 decoded meshes (lens and panel each engine) reconstructed with oriented bijections, exact coordinate consistency per source identity and no distinct-ID collapse. 540645 AABB candidate pairs, zero improper contacts with prior dyadic kernel. Godot position max .007663902mm, corner normal .132973deg; Blender OBJ wall normal .757068/.758469deg still fails .5deg. 11 prior exact controls pass.
Limits: Static self-contact on four decoded meshes only, prior exact kernel not formally verified; no inter-part containment, continuous analytic or motion/true thickness certificate. Original Blender direct-authoring path historical, not rerun. No production or artistic approval.
Reuse: Revalidate actual decoded arrays with identity and winding checks, run exact contact kernel, maintain separate normal transport and combined assembly safety gates.

## Local reproducibility
Archive APEX_Shape_Language_0.6.1-C_REV2-C2A_Variational_Fairing.zip, 68789015 bytes, 74 entries, CRC and 73 manifest hashes verified, SHA256 88720ed850c2fdf0f8b443c33b29be9a8a8b70b40817faf910611ec2c8372fe1.
- variational.py 955be09ecd83be0c38e627799c142b99c839034135d9fd962aa4d97cadf705c8
- fine.py 183097866ffd156929fcb07e0d6b91e2f4de206e119a170aa19778279d00dac5
- decoded.py ec47070d41968b59266bc3ade5007e980c4be837876888fa241c90e7305fd6f1
- verify.py 5ce8dc5a80956bc2ba74ea6a0137defe1cf6524918b3da7e5e9fec3ce33f2c41
- evidence/variational.json da90734f7734134eb72a8b7508310e0f981bf878e535b2c2c03a312144198f0a
- evidence/fine.json f79335e314da8323d14b33f572d465ac8d5896181a0473982fd9797f5209c17c
- evidence/decoded.json 09253056ebfe3a051b4b4bc939f91e8ff83cc759e1fbfcfcdb1f1e8b6a938674
- evidence/verify.log ae0ace0ba9e21a738b0691d99a079390532fb64be78226d86131a5ff10bb234f

Restore using tested restore.sh; rerun historical suites, variational.py, fine.py, preview.py, native replay, decoded_initial.py (negative comparator), decoded.py, verify.py using README. Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, Blender 5.3 RC f78a5e153839, Godot 4.7.2 ed1daf0bf. Frozen .5mm/2degree/10% fairing gate unchanged; no mesh selected so no new remesh/candidate native evaluation. Numerical curvature diagnostic only, no new render or independent artistic judgment. Feature-aligned topology, optics, generic DSL, global continuous/combined safety, DV26/DV29 and 0.7 remain open. References: Greiner, Variational Design and Fairing of Spline Surfaces, DOI 10.1111/1467-8659.1330143; SciPy SLSQP API; https://docs.godotengine.org/en/stable/classes/class_arraymesh.html. No local private source or geometry uploaded.

Concurrent registry update reconciled against e5e1eb95595edf9e2bfc87375568b0ef7827c122; no prior record replaced.
