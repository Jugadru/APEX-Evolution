# ASL 0.6.1-C REV2-C2B — nonlinear tensor fairing and feasibility (2026-12-11)

Memory recovered before modeling at 98176008babf32dd4ccf3f90cc45dd0f37b5f719 (731 records); registry base 0dcb2f776986d0963330bfeac142897b42fbaec6. Original C2A ZIP SHA256 88720ed850c2fdf0f8b443c33b29be9a8a8b70b40817faf910611ec2c8372fe1; 73 C2A and 168 nested C1 manifest hashes verified, six Blender parts verified. 175 prior and 11 new verification methods pass. Same C1 geometry retained, 44670 triangles. No new optical, artistic or production approval, no assets or model weights changed.

## ASL-061CR2C2B-TENSOR — Protected tensor-modulated spline and actual angular cuts
Status: SCOPED.
Evidence: 27 compact quintic distance basis functions modulated by 1,x/240,y/80 (81 coefficients); shared correction and protected H/outer boundary retained. Actual normal-angle cone supporting linear cuts replace conservative slope magnitude surrogate. Analytic basis and energy derivatives checked by finite differences; endpoint two-jets and protected value/gradient controls pass.
Limits: Scalar graph and separable modulation, not arbitrary 3D or hierarchical B-splines. Sampled angular constraints, no continuous certificate. All tested correction candidates rejected.
Reuse: Use actual-angle cone constraints where graph normal depends affinely on slope, keep protected support and independent dense validation; do not confuse a solver's train objective with final fidelity.

## ASL-061CR2C2B-MULTIGRID — Training fairing pass does not survive shifted validation
Status: NEGATIVE_CONTROL.
Evidence: Same 2mm training grids: 27 fixed training 9.231730%, validation 8.644591%, drift .156830mm and angle 2.494934deg; fixed81 training 10.038455%, validation 9.310396%, drift .356216mm and angle 2.754920deg. Nonlinear dual-metric81 on 37179 train positions and 149300 development angle constraints: train 9.524328%, worst validation 9.075221%, .355688mm, 2.148357deg. All 0/3 pass original 10%/.5mm/2deg gates. Supplemental fixed81 fresh checks fail; initial fresh selection fallback checked 27 when neither eligible.
Limits: Restricted coefficient box, finite lattices, exposed earlier geometry and partially reused development grids. No optimization of general THB or independent 3D sculptural design. C1 unchanged.
Reuse: Optimize both physical energies jointly and audit off-grid maxima. Preserve failed candidates and selection fallback; report common minimum energy improvement and maximum drift, not isolated train pass.

## ASL-061CR2C2B-LP — Optimistic fixed-metric LP bound with exact stored dual witness
Status: SCOPED.
Evidence: Six 1mm lattices (224234 positions, 94544 active) for both graphs, coefficient box [-4,4], final .5mm/2deg. Concave quadratic energy tangent upper bounds and necessary angular/displacement cuts, dropping updated metric. Twelve LP iterations yield upper bound 9.9252508869%; second run identical report. 3528 rows, 82 columns, 82 nonzero dual multipliers. Exact rational verification of encoded LP dual residual box bound: 18132213027623520069196783694556417692695386945/182687704666362864775460604089535377456991567872 <1/10. Q PSD and fixed energy crosscheck pass.
Limits: Exact arithmetic verifies encoded float64 LP only. Construction of angle cuts, Hessians, basis and energy quadrature numerical, tiny support values omitted at 1e-14. Not exact certificate of physical spline infeasibility, global continuous proof or other bases/coefficient boxes. Optimistic relaxation is analysis, not an acceptance gate.
Reuse: When constrained fairing repeatedly stalls, build valid necessary relaxations and preserve dual witness; independently verify stored inequalities and distinguish numerical model construction from exact arithmetic. Change representation rather than silently lower target.

## ASL-061CR2C2B-REPLAY — Native decoded safety reproducibility on unchanged C1
Status: SCOPED.
Evidence: 175 historical verification methods rerun, 11 new. 20 fresh default OBJ imports (Blender 5.3 RC/Godot 4.7.2), four decoded position/normal buffers byte-identical to C2A. Repeated exact individual self-contact audit 540645 AABB pairs, zero improper contacts, report identical. Godot normal transport passes; Blender OBJ walls .757068/.758469deg >.5deg remain FAIL.
Limits: Unchanged C1 assembly (44670 triangles), no corrected fairing candidate mesh, direct Blender authoring not rerun; historical methods include report checks, not all optimization replay. No combined assembly/continuous safety, physical reference, optics, independent art or full 0.6.1/0.7.
Reuse: Reimport immutable source and verify actual buffers and repeated exact audit, retain separate importer normal failure, never present unchanged control as approval of a rejected new shape.

## Local reproducibility
Archive APEX_Shape_Language_0.6.1-C_REV2-C2B_Nonlinear_Fairing.zip, 74195043 bytes, 84 entries, CRC and 83 manifest hashes verified. SHA256 e999446e6f336ca1c83a7441dce07c72f927dbb508937b956f4552056a040677.
- study.py b185ea88d0f339217bde46c239f42b17f1c3f19db607bcc6d5575ba81ddd529e
- robust.py 6f041888bae06a30557335bcbeeed85023965023daaec7630cfba098b63e7560
- feasibility.py b0d0974132db9f8d25479b1c54df771cd58f4123878587cad550a4c45305903c
- exact_lp_witness.py 706996ad175c920883ce3240d13579ff748e53c208505f7c2c09fe49c40f7b92
- verify.py 83be882f4e218b123ca8e4744742254e7d80861a40095d60d5a60f99b124e5d0
- evidence/study.json e5bb8333f36c2e73994984ca6bc1d77e74020f52b664811bd83e3b127032d74d
- evidence/robust.json 80a3c3af97c627e4f9860880100c7136c3e6ae9f30125e3034d88573cd2ba062
- evidence/feasibility.json 7f1e9502c02f4c759450df425738189bd7751df397ab0b4373e1100190060c77
- evidence/lp_witness.npz f5f799ec0e19a95345fddac3bf3c1ef983c463181f9f91370f387a53fcc3bdf8
- evidence/exact_lp_witness.json 65fcbbe5b881051cee57b1c3b5ad7670d9039b48a4d7dcf08913797fd75d98c0
- evidence/decoded.json 09253056ebfe3a051b4b4bc939f91e8ff83cc759e1fbfcfcdb1f1e8b6a938674
- evidence/verify.log 0f3170f0f235ca78db7195a9692d0d36de05eb224fe54bb665b232b20987f1b4

Reproduce via README and immutable nested checkpoints, historical portable runner, study.py, robust.py, fresh_check.py, feasibility.py, exact_lp_witness.py, native_replay/native.sh, run_decoded.py, verify.py. Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, Shapely 2.1.2, CadQuery 2.8.0. Blender 5.3 RC f78a5e153839, Godot 4.7.2 ed1daf0bf. The LP analysis uses a relaxed objective only to bound original feasible solutions, not a reduced acceptance criterion. All candidates remain rejected; no new native fairing geometry or renders. Next: independent local control bases and a higher-confidence feasibility certificate, feature-aligned topology, optics, generic DSL. Preserve DV26/DV29 and all prior failures. No merge, model weight training or production promotion.
